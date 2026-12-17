"""Chapter Three — System Design and Methodology."""

BLOCKS = [
    ("h1", "SYSTEM DESIGN AND METHODOLOGY", "Chapter Three"),

    ("h2", "3.1 Overall System Architecture"),
    ("p",
     "The platform has five subsystems: the mechanical stage, the optical head, the embedded "
     "controller, the perception and AI layer, and the supervisory layer that sequences the "
     "process and logs it. Each has a defined interface and can be tested on its own. That "
     "separation is what allows the same control code to run against the digital twin during "
     "development and against the hardware during commissioning."),
    ("p",
     "The loop is closed through the camera. A frame of the field around the alignment mark is "
     "captured, the perception layer estimates lateral, angular and axial error, the supervisor "
     "converts the error into a move, and the embedded controller generates the step and "
     "direction signals. When the stage reports that the move is complete, a new frame is taken. "
     "The loop ends when the error is inside tolerance or a safety limit is reached. In parallel, "
     "every measurement and move is written to a structured log that supports calibration, fault "
     "diagnosis and training data. Figure 3-1 shows the arrangement."),
    ("fig", "placeholder", "Figure 3-1: Overall system architecture and signal flow",
     "A block diagram with five vertical groups: Mechanical (stage, motors, couplings), Optical (illumination, microscope, camera), Embedded control (ESP32, drivers, limit switches), Perception and AI (marker detection, wafer localisation, focus metric, learned model), and Supervisory control (sequencer, controller, logger, HMI). Arrows show camera frames upward and motion commands downward, with a feedback arrow from the stage to the camera. Use a clean black-and-white block diagram."),

    ("h2", "3.2 Requirements and Design Specifications"),
    ("p",
     "The requirements come from the intended use, the parts that were available and the cost "
     "and safety constraints in the front matter. They are written as measurable quantities so "
     "that Chapter Four can test them. Table 3-1 lists the principal ones; values that are "
     "targets rather than verified results are identified as such in the evaluation chapter."),
    ("table", "t3-1", "Table 3-1: System requirements and design targets",
     ["Requirement", "Target", "Rationale"],
     [
         ["X and Y travel", "\u00b15 mm (10 mm total)", "Covers the marker grid and die placement on a 50 mm wafer"],
         ["Z travel", "\u00b15 mm (10 mm total)", "Covers the focus range of the objective and substrate thickness variation"],
         ["Yaw travel", "\u00b15\u00b0", "Corrects wafer rotation during loading and clamping"],
         ["Axis resolution", "\u2264 1 \u00b5m", "Sufficient for sub-10 \u00b5m alignment with a proportional controller"],
         ["Alignment accuracy", "\u2264 10 \u00b5m", "Useful for prototype lithography and microfluidic features"],
         ["Alignment repeatability", "\u2264 5 \u00b5m (1\u03c3)", "Keeps repeated runs inside the same tolerance band"],
         ["Autofocus range", "\u2265 2 mm", "Covers the depth of field and substrate topography"],
         ["Field of view", "\u2265 1.5 \u00d7 1.1 mm", "Contains the mark and enough background for segmentation"],
         ["Substrate diameter", "50 mm", "Standard test wafer used in the project"],
         ["Load capacity", "\u2265 200 g", "Stage, wafer and fixture mass"],
         ["Footprint", "\u2264 400 \u00d7 300 mm", "Fits on a laboratory bench"],
         ["Power", "12 V DC, \u2264 60 W", "Extra-low voltage; compatible with a bench supply"],
         ["Cost", "\u2264 EGP 30,000", "Benchtop-project budget"],
     ],
     [4.2, 4.6, 6.2]),

    ("h2", "3.3 Mechanical Design"),
    ("h3", "3.3.1 Kinematic Configuration"),
    ("p",
     "The motion system is built around a commercial four-axis manual trimming stage (LT60-LM). "
     "The stage has a 60 \u00d7 60 mm platform and four micrometer-style knobs for X, Y, Z and "
     "yaw. In its original form it is adjusted by hand and locked. The project keeps the stage as "
     "the precision mechanism and adds motors at the knobs, so the fine screws still do the "
     "positioning and the motors do the setting."),
    ("p",
     "That choice has consequences. The knobs were designed for intermittent manual use, the "
     "bearings are not preloaded for motor torque, and the screws have backlash. The motorised "
     "version therefore limits the torque through the driver current, uses a compliant coupling, "
     "and homes every axis before a session so that the reference is repeatable. The axes are "
     "stacked serially: X carries Y, Y carries Z, and Z carries the yaw platform. Stacking is "
     "simple and stiff vertically, but each axis carries the errors of the ones above it. At the "
     "masses and speeds involved here that penalty is small, and a parallel flexure stage would "
     "have exceeded both the budget and the workshop capability."),
    ("p",
     "Coordinates follow the optical axis: the camera looks down Z, the image plane is X\u2013Y, "
     "and yaw is the rotation about Z. An image displacement to the right corresponds to a stage "
     "move to the left, and an upward image displacement corresponds to a negative Y move. The "
     "sign convention is checked during calibration because correcting in the wrong direction is "
     "the most common failure of a vision servo."),

    ("h3", "3.3.2 Motorised Knob Actuation"),
    ("p",
     "Each knob is driven by a stepper motor through a flexible coupling. The coupling absorbs "
     "shaft misalignment, isolates the knob so that it can still be turned by hand when the "
     "driver is disabled, and softens the shock if the stage reaches a stop. The motor sits on a "
     "laser-cut bracket bolted to the chassis, so it can be removed without dismantling the "
     "stage."),
    ("p",
     "The transmission is one-to-one, so the linear resolution follows from the screw lead p, "
     "the full steps per revolution N, the microstepping factor m and the ratio r:"),
    ("eq", "\u03b4 = p / (N \u00b7 m \u00b7 r)", "(3.1)"),
    ("p",
     "For a 1.8\u00b0 motor, a 2 mm lead and 1/16 microstepping this gives 0.625 \u00b5m per "
     "microstep. Friction, compliance and backlash make the achievable resolution coarser, but "
     "the calculation shows that the motor is not the limiting element. The torque needed at the "
     "knob is estimated from the axial force F, the lead and the screw efficiency \u03b7:"),
    ("eq", "T = (F \u00b7 p) / (2\u03c0 \u00b7 \u03b7)", "(3.2)"),
    ("p",
     "On a lightly loaded trimming stage F is dominated by preload and friction rather than by "
     "the wafer. A NEMA 17 motor therefore has ample margin, and the driver current is set below "
     "the motor rating so that a jam stalls the motor instead of damaging the screw. The smaller "
     "28BYJ-48 motors are used only on low-load auxiliary functions."),
    ("p",
     "Backlash is handled in software: a correction approaches the target from the same direction "
     "as the previous move, and a reversal adds a fixed overshoot before returning. The residual "
     "backlash is measured during calibration and carried into the error budget. Figures 3-2 and "
     "3-3 show the motorised assembly in CAD."),
    ("fig", "cad_stage_iso.png", "Figure 3-2: Isometric view of the motorised stage assembly",
     ""),
    ("fig", "cad_stage_side.png", "Figure 3-3: Side view of the stage assembly showing the motor brackets, couplings, and the four-axis trimming platform",
     ""),

    ("h3", "3.3.3 Chassis and Structural Design"),
    ("p",
     "The chassis is laser-cut from medium-density fibreboard. MDF is stable, cheap and easy to "
     "cut in the university workshop. The set consists of a base plate, two motor plates, a rear "
     "support plate and interlocking tabs that locate the parts during assembly. Figure 3-4 shows "
     "the flat-pack parts and Figures 3-5 and 3-6 the assembled frame."),
    ("p",
     "Stiffness, not strength, governs the design: any flexure in the frame appears as lost "
     "repeatability. The base plate resists bending under motor torque, and the motor plates are "
     "braced against the base and the rear plate. Critical joints are bolted rather than glued so "
     "that plates can be shimmed or replaced, and rubber feet isolate the frame from the bench. "
     "The microscope column is attached to the base plate but not to the stage, because a camera "
     "that moved with the wafer would see no relative motion."),
    ("fig", "chassis_parts_flatlay.jpeg", "Figure 3-4: Laser-cut MDF chassis parts before assembly",
     ""),
    ("fig", "chassis_assembly_1.jpeg", "Figure 3-5: Partially assembled chassis showing the base plate, motor plates, and interlocking tabs",
     ""),
    ("fig", "chassis_assembly_2.jpeg", "Figure 3-6: Assembled chassis viewed from the opposite side",
     ""),

    ("h3", "3.3.4 Bill of Materials"),
    ("p",
     "Table 3-2 lists the principal components. Costs are grouped by vendor because invoices were "
     "issued that way; the detailed analysis in Chapter Four uses the same subtotals. The optical "
     "and precision-motion group dominates the budget, which is expected: the microscope and the "
     "stage are the two parts that cannot be substituted without losing performance."),
    ("table", "t3-2", "Table 3-2: Principal bill of materials",
     ["Category", "Component", "Qty", "Vendor", "Cost (EGP)"],
     [
         ["Motion", "NEMA 17 stepper motor, 17HS4401, 1.7 A", "7", "RAM", "see subtotal"],
         ["Motion", "28BYJ-48 stepper motor, 5 V, 0.1 A", "3", "Makers", "see subtotal"],
         ["Motion", "A4988 stepper driver, 2 A", "6", "Ampere", "see subtotal"],
         ["Motion", "CNC shield", "2", "RAM", "\u2014"],
         ["Motion", "GT2 pulley, 20 teeth, 5 mm bore", "2", "RAM", "\u2014"],
         ["Motion", "GT2 timing belt, 6 mm", "2", "Future", "\u2014"],
         ["Motion", "Lead screw, 8 mm", "2", "Makers", "\u2014"],
         ["Motion", "Lead screw nut housing, 8 mm", "2", "Future", "\u2014"],
         ["Motion", "Smooth rod, 8 mm \u00d7 1 m", "3", "Future", "\u2014"],
         ["Motion", "LM8UU linear bearing, 8 mm", "6", "Future", "\u2014"],
         ["Motion", "UC608ZZ sliding wheel bearing, 8 \u00d7 22 \u00d7 7 mm", "3", "UGE", "182.40"],
         ["Motion", "Flexible coupling, 5 mm to 8 mm", "5", "RAM", "\u2014"],
         ["Motion", "Rigid/flex coupler, M8 to 5 mm", "1", "Supplier A", "114.48"],
         ["Motion", "Aluminium flexible coupling, L25 \u00d7 D19 mm", "5", "Supplier A", "1,084.73"],
         ["Motion", "M3 threaded hex spacer, 20 mm", "3", "Supplier A", "239.36"],
         ["Structure", "Laser-cut MDF chassis set", "1", "Local workshop", "in-kind"],
         ["Control", "ESP32 development board, 30-pin", "2", "RAM", "\u2014"],
         ["Control", "Micro switch (endstop)", "6", "RAM", "\u2014"],
         ["Control", "Emergency stop, normally closed", "1", "Local", "\u2014"],
         ["Control", "12 V, 5 A power supply", "1", "Local", "\u2014"],
         ["Optics", "Trinocular microscope, 40X\u20135000X", "1", "AliExpress", "12,011.09"],
         ["Optics", "XYZR manual trimming stage, LT60-LM", "1", "AliExpress", "6,871.50"],
         ["Optics", "Stage micrometer, 0.01 mm", "1", "AliExpress", "1,279.13"],
         ["Optics", "Ocular reticle, 933 divisions", "1", "AliExpress", "999.00"],
         ["Optics", "USAF 1951 dark-field target", "1", "AliExpress", "2,278.13 (pair)"],
         ["Optics", "USAF 1951 light-field target", "1", "AliExpress", "\u2014"],
         ["Optics", "Vacuum pump kit", "1", "AliExpress", "500.00"],
         ["Optics", "USB camera and adapter", "1", "Included", "\u2014"],
     ],
     [2.4, 7.0, 1.2, 2.4, 2.0]),

    ("h2", "3.4 Optical and Imaging Subsystem"),
    ("h3", "3.4.1 Microscope and Camera"),
    ("p",
     "The optical head is a trinocular compound microscope covering 40X to 5000X. The trinocular "
     "port carries a USB camera through a C-mount adapter, and the camera is focused parfocally "
     "with the eyepieces so that the operator and the software see the same focal plane. The "
     "magnification is chosen so that the alignment mark fills a useful part of the frame: too "
     "small and the centroid is dominated by noise, too large and the mark leaves the field "
     "before the correction finishes."),
    ("p",
     "A 4X objective with a 0.5X adapter gives roughly 1.5 \u00d7 1.1 mm of field, which holds a "
     "1.2 mm cross with margin for a 1 mm correction. Higher magnifications are used for "
     "inspection and for the calibration targets. The camera mount is tightened and the cable is "
     "strain-relieved, because relative motion between camera and objective shifts the estimate. "
     "A frame is only used after the stage has settled, and the controller waits for that frame "
     "before issuing the next move."),

    ("h3", "3.4.2 Calibration Targets"),
    ("p",
     "Three targets support calibration: a stage micrometer with 10 \u00b5m divisions for the "
     "pixel scale, a 933-division ocular reticle as an independent scale and linearity check, and "
     "a USAF 1951 target in dark-field and light-field versions for resolution and focus "
     "response. The procedure is to focus the target, capture an image, measure the pixel "
     "positions of two known features, compute the scale from Equation (2.4), and store it with "
     "the magnification, camera setting and illumination level. The measurement is repeated at "
     "several points across the field, and the residual distortion is fitted with a low-order "
     "polynomial and applied as a correction."),

    ("h3", "3.4.3 Illumination and Image Quality"),
    ("p",
     "Illumination is a current-controlled white LED through the condenser, with a diffuser to "
     "reduce spatial non-uniformity. In transmission mode the marker is dark on a bright "
     "background, which suits Otsu segmentation; reflective samples use a ring light and an "
     "inverted polarity. Mean intensity, contrast and sharpness are logged with every frame. A "
     "sudden drop in intensity indicates a lamp fault or an obstruction, and a sudden drop in "
     "sharpness indicates lost focus or a collision. These checks are the first line of fault "
     "detection, ahead of the learned anomaly detection described in Section 3.6.4."),

    ("h2", "3.5 Electronics and Embedded Control"),
    ("h3", "3.5.1 Controller Architecture"),
    ("p",
     "The controller is built on an ESP32, a CNC shield and A4988 drivers. The ESP32 provides a "
     "dual-core processor, hardware timers, enough GPIO and Wi-Fi at low cost; the shield gives "
     "step/direction/enable wiring for each axis; the A4988 sets current with a trimmer and "
     "microsteps up to 1/16. The board accepts high-level commands (move, home, stop) over serial "
     "or network and returns position, limit-switch state and fault flags. Step generation runs "
     "on hardware timers so that communication cannot disturb the motion, and commands carry "
     "sequence numbers and acknowledgements so that a lost message does not leave the stage in an "
     "unknown state. Table 3-3 lists the modules."),
    ("table", "t3-3", "Table 3-3: Electronic modules and their functions",
     ["Module", "Quantity", "Function", "Key specification"],
     [
         ["ESP32 DevKit, 30-pin", "2", "Motion sequencing, communication, safety logic", "240 MHz dual-core, 3.3 V GPIO"],
         ["CNC shield", "2", "Driver breakout and axis connectors", "3/4-axis, 12\u201336 V"],
         ["A4988 driver", "6", "Stepper current control and microstepping", "2 A peak, 1/16 microstep"],
         ["NEMA 17 motor", "7", "Stage and handling actuation", "1.7 A, 1.8\u00b0, 0.4 N\u00b7m"],
         ["28BYJ-48 motor", "3", "Low-load auxiliary actuation", "5 V, unipolar, geared"],
         ["Micro switch", "6", "Endstop and home reference", "Normally open, 5 V"],
         ["Emergency stop", "1", "Category-0 stop", "Normally closed, latching"],
         ["Power supply", "1", "12 V DC bus", "12 V, 5 A, fused"],
         ["Buck converter", "1", "5 V and 3.3 V rails", "2 A, isolated"],
         ["Vacuum pump", "1", "Wafer grip", "12 V, \u2264 1 A"],
         ["Solenoid valve", "1", "Vacuum attach/detach", "12 V, normally closed"],
     ],
     [4.2, 1.6, 5.4, 3.8]),

    ("h3", "3.5.2 Stepper Sizing and Microstepping"),
    ("p",
     "The motors are sized for torque margin, not speed. The stage moves slowly, so holding torque "
     "against friction and gravity matters more than acceleration. A NEMA 17 motor supplies about "
     "0.4 N\u00b7m, roughly an order of magnitude above the estimate, and the driver current is set "
     "near 70% of the rating to keep the motor cool and to make a jam stall rather than damage the "
     "stage. Microstepping improves smoothness and resolution but not accuracy: a microstep is a "
     "command, not a guaranteed position. Accuracy therefore comes from the vision loop rather "
     "than from the step count, so the open-loop calibration of the stage can stay modest."),

    ("h3", "3.5.3 Homing, Limits, and Safety"),
    ("p",
     "Each session starts with homing: the axis moves towards its switch at reduced speed, stops "
     "when the switch triggers, and backs off by a fixed distance. The home position becomes the "
     "origin, and homing is repeated after a limit event or a controller reset because the "
     "absolute position is otherwise unknown. Safety has three independent layers. Mechanical "
     "stops prevent the screws from disengaging; limit switches remove step pulses before the "
     "stop is reached and the emergency stop cuts driver power; software refuses commands outside "
     "the soft limits and halts the motion if the marker is lost or the sharpness collapses."),

    ("h2", "3.6 Perception and AI Layer"),
    ("h3", "3.6.1 Marker Detection and Centroid Estimation"),
    ("p",
     "Each frame is converted to grayscale and thresholded with Otsu's method. Contours are "
     "extracted, the largest one is taken as the marker, and its centroid comes from the moments "
     "in Equation (2.5). The pixel offset from the image centre is multiplied by the calibrated "
     "scale and mapped to stage axes. The largest-contour rule is simple and works when the "
     "marker dominates the field, but a scratch or a dust particle can produce a larger blob. A "
     "shape check is therefore applied: the contour must fall inside an area range and have a "
     "bounding-box aspect ratio consistent with a cross. If it fails, the frame is rejected and "
     "the previous correction is repeated or the sequence pauses. Figure 3-7 shows the result on "
     "a twin image."),
    ("fig", "fig_autoalignment.png", "Figure 3-7: Marker detection on a digital-twin camera frame, showing the segmented contour (green), the estimated centroid (green cross), and the image centre (blue cross)",
     ""),
    ("p",
     "The conversion to metres uses the known marker width: with a physical width W and a "
     "detected width w in pixels, s = W/w and the lateral error is e = s(p_marker \u2212 p_centre). "
     "Both axes share the scale because the pixels are square; residual anisotropy is removed by "
     "the calibration polynomial."),

    ("h3", "3.6.2 Wafer Localisation"),
    ("p",
     "The wafer is located with a Hough-circle detector on a blurred grayscale image. The radius "
     "gives an independent scale check, because the wafer radius is known, and the centre gives a "
     "coarse alignment vector before the marker enters the field of view. This matters during "
     "loading, when the wafer may sit several millimetres from nominal, which is outside the "
     "marker camera's field. The detector is parameter-sensitive: the accumulator threshold must "
     "be low enough for a partly occluded edge and high enough to reject shadows. A least-squares "
     "circle fit on the extracted edge points would be less sensitive and is left as future work. "
     "Figure 3-8 shows the detection on the end-effector camera."),
    ("fig", "fig_scara_ef_camera.png", "Figure 3-8: Wafer localisation in the end-effector camera: the wafer edge and the estimated wafer centre (red cross)",
     ""),

    ("h3", "3.6.3 Autofocus Metric and Search"),
    ("p",
     "Focus quality is the variance of the Laplacian over a region of interest centred on the "
     "marker, as in Equation (2.3). The region of interest reduces the influence of the "
     "background and the computation cost, and the value is published for every frame so the "
     "controller always has a current measurement."),
    ("p",
     "The search is coarse then fine. The coarse pass samples ten positions across the Z range and "
     "records sharpness at each; the fine pass samples ten positions in a narrow window around "
     "the best coarse point. The stage settles before each frame, because a sharpness value taken "
     "during motion is meaningless. It takes more samples than a minimal optimiser would, in "
     "exchange for robustness against a noisy metric. Figure 3-9 shows a trace "
     "recorded during development; the peak marks the focus position, and the asymmetry reflects "
     "objective aberrations and illumination."),
    ("fig", "fig_focus_curve.png", "Figure 3-9: Representative focus-response trace obtained during development, showing Laplacian variance against Z position",
     ""),
    ("p",
     "The trace is illustrative, not a result. It shows that the metric has a clear maximum and "
     "that the coarse-to-fine search can find it. Repeatability of the peak, the effect of "
     "illumination and the effect of sample texture belong to the experimental plan in Chapter "
     "Four."),

    ("h3", "3.6.4 AI-Assisted Error Estimation"),
    ("p",
     "The classical pipeline is deterministic and easy to inspect, but it depends on a hand-tuned "
     "threshold, assumes a high-contrast marker, and ignores lens distortion and illumination "
     "gradients. The learned component is trained to predict the residual error left by the "
     "classical estimate rather than to replace it."),
    ("p",
     "Training samples come from the twin: an image, the ground-truth pose and the classical "
     "estimate. The target is the difference between the last two. Inputs are the image, the "
     "classical estimate and a small feature vector (contrast, mean intensity, sharpness, blob "
     "area, second moments). The model is a compact convolutional network with a regression head "
     "that outputs \u0394x, \u0394y, \u0394\u03b8 and \u0394z with an uncertainty. Domain "
     "randomisation varies illumination, contrast, noise, blur, distortion and background, and a "
     "small set of real images with stage-derived ground truth is used for fine-tuning. When the "
     "predicted uncertainty is high the controller falls back to the classical estimate and takes "
     "a smaller step. The model is not yet deployed on the hardware; Section 4.9 states what that "
     "means for the claims in this thesis."),

    ("h2", "3.7 Closed-Loop Control Strategy"),
    ("h3", "3.7.1 Control Architecture"),
    ("p",
     "The controller is a discrete-time vision servo. At each iteration the perception layer "
     "returns e = [e_x, e_y, e_\u03b8, e_z]\u1d40, the controller computes u = [u_x, u_y, "
     "u_\u03b8, u_z]\u1d40, the stage moves and settles, and a new frame is taken. The loop stops "
     "when the lateral, angular and axial errors are inside their thresholds or when the "
     "iteration limit is reached. The loops are separate because their dynamics differ: the "
     "lateral loop is fastest, the yaw axis has more inertia and backlash, and the axial loop is "
     "slowest because every sample needs a settle. A sequencer decides which loop runs at each "
     "stage of the process (Figure 3-10)."),
    ("fig", "placeholder", "Figure 3-10: Closed-loop vision-based control architecture",
     "A control block diagram with the reference (image centre and focus setpoint), the error junction, the discrete-time controller, the stage dynamics, and the camera/perception block in the feedback path. Show the lateral, angular, and axial loops as three parallel branches with a coordinator block. Use standard control-symbol shapes in black and white."),

    ("h3", "3.7.2 Alignment Control Law"),
    ("p",
     "The lateral controller is proportional, with saturation and a deadband:"),
    ("eq", "u(k) = sat(K_{p} \u00b7 e(k), u_{max})", "(3.3)"),
    ("p",
     "where K_{p} is the gain and u_{max} the largest permitted step. Saturation stops a large "
     "initial error from driving the stage out of the field or into a stop; the deadband stops "
     "the controller chasing noise around zero. The gain is 0.3, the step limit 1 mm and the "
     "deadband 10 \u00b5m, all set in the twin and to be retuned on the hardware. For a "
     "first-order plant with unity gain the discrete proportional law converges for 0 < K_{p} < "
     "2, so 0.3 gives a monotonic approach with margin. The effective gain is lower than nominal "
     "because of the lag between command and settled image, and the loop waits for the settle "
     "before taking the next frame."),
    ("p",
     "Convergence is declared when"),
    ("eq", "\u2016e(k)\u2016\u2082 \u2264 \u03b5_{align}", "(3.4)"),
    ("p",
     "with \u03b5_{align} set to 10 \u00b5m for the first campaign and 5 \u00b5m once the stage "
     "repeatability is known. If the error has not fallen after three iterations the controller "
     "reverses its approach to take up backlash and tries again; if it still fails, the sequence "
     "pauses and asks the operator."),

    ("h3", "3.7.3 Autofocus Control"),
    ("p",
     "Autofocus has two modes. Search mode runs the coarse-to-fine scan of Section 3.6.3 and "
     "moves to the best position; tracking mode uses the previous focus position as a prior and "
     "scans a short window around it when stepping across a wafer. Because the metric is a scalar "
     "rather than a direct height measurement, the search is treated as a one-dimensional "
     "optimisation: a quadratic fit around the peak gives a sub-sample estimate and reduces the "
     "number of frames. The fit is accepted only when the residual is small and the peak is "
     "well defined; otherwise the best sample is used directly."),

    ("h3", "3.7.4 Yaw Correction"),
    ("p",
     "Yaw comes from the orientation of the marker, computed from the central moments of the "
     "segmented shape:"),
    ("eq", "\u03b8 = \u00bd \u00b7 atan2(2\u03bc\u2081\u2081, \u03bc\u2082\u2080 \u2212 \u03bc\u2080\u2082)", "(3.5)"),
    ("p",
     "A cross has four-fold symmetry, so the estimate is ambiguous by 180\u00b0; the ambiguity is "
     "resolved from the known nominal wafer orientation. The yaw loop uses a smaller gain and a "
     "larger deadband than the lateral loop because the axis has more backlash."),

    ("h3", "3.7.5 Sequencing and State Machine"),
    ("p",
     "The process runs as a finite-state machine: idle, home, load, coarse-align, fine-align, "
     "focus, expose, step and unload. Transitions follow completion of the previous state and "
     "satisfaction of the convergence test, and any fault moves the machine to a safe state with "
     "the drivers disabled and the operator notified. The same logic was first written as a "
     "behaviour tree in the development environment, which allowed it to be tested in the twin "
     "before it was run on hardware. The wafer map is a 5 \u00d7 5 grid with 10 mm spacing, "
     "visited in a serpentine order to reduce travel. The residual error and focus position of "
     "each die are recorded, which produces a wafer map of the errors."),

    ("h2", "3.8 Software Architecture and Digital Twin"),
    ("p",
     "The software has four layers: device drivers (camera, motion controller, vacuum), perception "
     "(image processing and the learned model), control (controllers and sequencer) and "
     "application (operator interface, logger, exporter). Layers communicate through defined "
     "interfaces, so a change in one does not force a change in the others."),
    ("p",
     "The twin reproduces the kinematics, camera, wafer and process sequence in a physics-based "
     "simulation. It was built first, which let the perception and control code be written before "
     "the hardware existed. The stage is modelled as three prismatic joints and one revolute "
     "joint, the camera as a pinhole sensor with configurable resolution and field of view, and "
     "the wafer as a 50 mm disc carrying a 5 \u00d7 5 grid of crosses. The twin publishes frames "
     "and joint states and accepts position commands, so swapping the device layer moves the same "
     "control code from simulation to hardware. It does not reproduce friction, backlash, "
     "vibration or optical aberration, and that gap is one of the threats to validity in Chapter "
     "Four. Figures 3-11 and 3-12 show the twin."),
    ("fig", "fig_litho_sim.png", "Figure 3-11: Digital twin of the benchtop station: the microscope objective above the motorised stage, and the wafer carrying its 5 \u00d7 5 marker grid",
     ""),
    ("fig", "placeholder", "Figure 3-12: Stage and wafer view in the digital twin, showing the 5 \u00d7 5 marker grid",
     "Close-up screenshot of the digital-twin stage viewed from above, with the wafer filling most of the frame and the 5 \u00d7 5 grid of cross markers clearly visible. Crop the simulation view so that no toolbars, console output, or desktop background appear."),
    ("p",
     "The data model stores every measurement with a timestamp, wafer and die identifier, "
     "estimated error, applied correction, focus metric and controller state. The schema is "
     "self-describing and is exported in a structured format, so a future gateway can map it to "
     "OPC UA or SECS/GEM without touching the application layer."),

    ("h2", "3.9 Robotic Wafer Handling Cell"),
    ("h3", "3.9.1 Kinematics and Configuration"),
    ("p",
     "The handling cell is a SCARA-style arm with a vertical carriage and two revolute joints. "
     "The carriage lifts the wafer from a cassette, the shoulder and elbow provide planar motion, "
     "and the end effector carries a vacuum gripper and a downward camera. Link lengths of 0.55 m "
     "and 0.40 m give about 0.95 m of reach in a compact folded envelope. Forward kinematics and "
     "the Jacobian follow Equations (2.6) and (2.7); inverse corrections use the pseudoinverse, "
     "which behaves well near singularities and gives a least-squares solution for a noisy "
     "offset. Joint commands are issued as one-second trajectories with 10 mm tolerance for "
     "transfer moves and 1 mm for alignment moves (Figure 3-13)."),
    ("fig", "fig_scara_cell.png", "Figure 3-13: SCARA wafer-handling cell in the digital twin, showing the wafer stack, spinner, microscope, developer, and inspection stations",
     ""),

    ("h3", "3.9.2 Station Sequence"),
    ("p",
     "The cell models five stations: wafer stack, spinner, DLP/microscope, developer and "
     "inspection. The cycle picks the wafer, moves it through the stations, waits for the process "
     "time at each, and returns it to the stack. Table 3-4 lists the poses and process times used "
     "in the twin."),
    ("table", "t3-4", "Table 3-4: Station poses and process times in the handling cell",
     ["Station", "Shoulder (rad)", "Elbow (rad)", "Process time (s)", "Function"],
     [
         ["wafer_stack", "0.735", "0.792", "0", "Cassette pick and return"],
         ["spinner", "2.262", "0.000", "5", "Photoresist spin coating"],
         ["dlp_microscope", "2.827", "0.679", "5", "Exposure and microscope inspection"],
         ["dev", "\u22122.375", "0.509", "5", "Development"],
         ["inspection", "\u22121.301", "1.074", "5", "Final optical inspection"],
     ],
     [3.6, 3.0, 3.0, 2.8, 2.6]),

    ("h3", "3.9.3 Vacuum End Effector"),
    ("p",
     "The end effector uses a vacuum cup connected to a pump through a solenoid valve. Attach "
     "energises the valve and starts the pump; detach vents the line. In the twin the grip is a "
     "detachable joint created when the vacuum is on, and the sequence waits for the grip before "
     "lifting and for the wafer to land before releasing, which prevents the two classic failures "
     "of dropping the wafer and leaving it stuck to the cup. In hardware a pressure switch "
     "monitors the line: if it opens during transfer, the motion stops and the arm returns to the "
     "pick position."),

    ("h3", "3.9.4 Vision-Based Wafer Centering"),
    ("p",
     "The end-effector camera looks down at the wafer before the gripper closes. The Hough "
     "detector returns the wafer circle, and the offset between its centre and the image centre "
     "becomes a Cartesian correction using the known radius. The correction is mapped to joints "
     "through the Jacobian pseudoinverse and applied before the pick; the loop repeats until the "
     "offset is under the acceptance threshold or the iteration limit is reached. The structure "
     "is the same as the stage alignment loop \u2014 deterministic estimate, proportional "
     "correction with saturation, convergence test, fallback \u2014 which keeps the behaviour "
     "predictable and lets both subsystems share diagnostics."),

    ("h2", "3.10 Integration and Development Process"),
    ("p",
     "Development ran in four passes. The twin and the perception pipeline came first. Control "
     "loops and sequencing were added and tested in simulation. The work then moved to hardware: "
     "chassis and stage assembled, motors commissioned, camera mounted. The last pass integrated "
     "the subsystems and started calibration. Each pass left something testable and "
     "version-controlled, which made it possible to tell a logic error from a calibration error "
     "from a hardware fault."),
    ("p",
     "Integration also exposed what the twin could not model. The motor mounts were more compliant "
     "than assumed, the manual stage had more backlash, the illumination was less uniform, and "
     "there was latency between a frame and the stage position. Each was handled with a physical "
     "fix (stiffer mounts), a calibration (flat-field correction) or a software change "
     "(timestamp-based frame-to-motion association). Those corrections are recorded here because "
     "they are the practical content of the method and because they set up the limitations "
     "discussed in Chapter Four."),
]
