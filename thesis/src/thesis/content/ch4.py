"""Chapter Four — Experimental Setup and Engineering Evaluation."""

BLOCKS = [
    ("h1", "EXPERIMENTAL SETUP AND ENGINEERING EVALUATION", "Chapter Four"),

    ("h2", "4.1 Evaluation Strategy"),
    ("p",
     "The campaign has to answer two questions: whether the platform meets Table 3-1, and "
     "where it stops working. Compliance needs repeated trials and a statistic; "
     "characterisation needs a sweep across conditions and a response curve. Both are written "
     "here as a protocol, because the hardware loop is still in commissioning. Numbers taken "
     "from the twin or from the partial assembly are marked as observations, not results."),
    ("p",
     "Each subsystem is tested on its own before the combined run. Alignment, autofocus and "
     "handling fail in different ways, and a fault in a combined sequence is hard to trace. "
     "The end-to-end test is run once the three parts pass their own criteria."),

    ("h2", "4.2 Physical Testbed"),
    ("p",
     "The platform sits on a laboratory bench with vibration isolation. The microscope column "
     "is bolted to the base plate and the stage is fixed beside it, so the camera does not move "
     "with the wafer. A host computer runs the perception, control and logging software and "
     "talks to the camera over USB and to the ESP32 over serial."),
    ("p",
     "The reference is a calibration wafer carrying crosses at measured positions. The "
     "positions are checked with the stage micrometer and the reticle and used as ground truth. "
     "The wafer is clamped the same way as a production wafer, so loading error is included in "
     "the measurement rather than removed from it."),
    ("p",
     "Temperature, humidity and lamp warm-up are recorded for each session. The illuminator is "
     "left for fifteen minutes before the first frame, because intensity drift during warm-up "
     "shifts the Otsu threshold. Every session starts with homing, and the pixel scale is "
     "re-measured whenever the camera or the objective is changed."),
    ("fig", "placeholder", "Figure 4-1: The assembled benchtop lithography platform with the team",
     "A photograph of the complete physical system on the laboratory bench: the MDF chassis, the motorised trimming stage, the trinocular microscope, the camera, the controller enclosure, and the host computer. Include the team members standing behind the bench. Landscape orientation, well lit, with the whole platform visible."),

    ("h2", "4.3 Alignment Experiments"),
    ("p",
     "The alignment test measures how well the controller returns a marker from a known offset "
     "to the optical axis. The factors are the initial offset, the illumination level and the "
     "marker contrast. The recorded outcomes are the number of iterations, the final lateral "
     "and angular error, the elapsed time and a success flag. Each condition is repeated thirty "
     "times in randomised order so that drift does not favour one level."),
    ("p",
     "A trial starts with the stage at a random offset inside the stated range. The controller "
     "runs until the convergence test passes or the iteration limit is reached. The residual is "
     "then measured on a fresh frame with the controller disabled, using a template match "
     "rather than the centroid estimator that drove the loop. Using the same estimator for both "
     "jobs would hide its bias. Table 4-1 gives the design."),
    ("table", "t4-1", "Table 4-1: Alignment experiment design",
     ["Factor", "Levels", "Trials per level", "Purpose"],
     [
         ["Initial lateral offset", "0.1, 0.5, 1.0, 2.0 mm", "30", "Convergence and capture range"],
         ["Illumination level", "80%, 100%, 120% of nominal", "30", "Sensitivity to segmentation bias"],
         ["Marker contrast", "High, medium, low", "30", "Robustness to poor images"],
         ["Approach direction", "Positive and negative", "30", "Backlash asymmetry"],
     ],
     [4.2, 5.0, 2.8, 3.0]),

    ("h2", "4.4 Autofocus Experiments"),
    ("p",
     "The autofocus test measures the distance between the Z position chosen by the search and "
     "a reference focus position. The reference is set by a fine manual sweep and confirmed by "
     "the sharpness peak. The stage is then defocused by a known amount and the routine is run. "
     "Large initial defocus tests the capture range of the coarse pass; small defocus tests the "
     "resolution of the fine pass. Contrast and sample texture are varied because both change "
     "the shape of the focus curve. Table 4-2 gives the design."),
    ("table", "t4-2", "Table 4-2: Autofocus experiment design",
     ["Factor", "Levels", "Trials per level", "Purpose"],
     [
         ["Initial defocus", "\u00b10.1, \u00b10.25, \u00b10.5, \u00b11.0 mm", "20", "Capture range and convergence"],
         ["Illumination level", "80%, 100%, 120% of nominal", "20", "Contrast sensitivity"],
         ["Sample texture", "Smooth, patterned, rough", "20", "Metric robustness"],
         ["Search mode", "Coarse-fine, tracking", "20", "Comparison of search strategies"],
     ],
     [4.2, 5.0, 2.8, 3.0]),

    ("h2", "4.5 Wafer Handling Experiments"),
    ("p",
     "The handling test runs the full station sequence and returns the wafer to the stack. A "
     "trial succeeds if the wafer is gripped, transferred, placed and released without a fault. "
     "Placement error is read from the end-effector camera before release, and cycle time is "
     "measured from the start of the pick to the end of the release. Fifty cycles are run for "
     "each station pair, with a subset at reduced vacuum to check that a lost grip stops the "
     "motion. Table 4-3 gives the design."),
    ("table", "t4-3", "Table 4-3: Handling experiment design",
     ["Factor", "Levels", "Trials per level", "Purpose"],
     [
         ["Station pair", "Five consecutive pairs", "50", "Full sequence coverage"],
         ["Wafer load", "Nominal, +20%", "50", "Torque margin"],
         ["Vacuum level", "Nominal, reduced", "50", "Loss-of-grip detection"],
         ["Transfer height", "Nominal, +2 mm", "50", "Clearance robustness"],
     ],
     [4.2, 5.0, 2.8, 3.0]),

    ("h2", "4.6 Metrics and Acceptance Criteria"),
    ("p",
     "Every metric is computed from the log, so the definition has to be fixed before the "
     "first trial. Accuracy is the mean signed error, repeatability the standard deviation of "
     "the error, and the two are reported separately following ISO 5725. Success rate is the "
     "fraction of trials that meet the criterion, quoted with a Wilson interval. Table 4-4 "
     "lists the metrics and the targets."),
    ("table", "t4-4", "Table 4-4: Metrics and acceptance criteria",
     ["Metric", "Definition", "Target"],
     [
         ["Lateral alignment accuracy", "Mean residual X\u2013Y error after convergence", "\u2264 10 \u00b5m"],
         ["Lateral alignment repeatability", "Standard deviation of the residual", "\u2264 5 \u00b5m"],
         ["Angular alignment accuracy", "Mean residual yaw error", "\u2264 0.1\u00b0"],
         ["Convergence iterations", "Iterations to reach tolerance", "\u2264 5"],
         ["Alignment time", "Start to convergence", "\u2264 20 s"],
         ["Autofocus accuracy", "Mean absolute Z error", "\u2264 20 \u00b5m"],
         ["Autofocus repeatability", "Standard deviation of Z", "\u2264 10 \u00b5m"],
         ["Autofocus time", "Start to selected position", "\u2264 30 s"],
         ["Handling success rate", "Successful pick-and-place cycles", "\u2265 95%"],
         ["Placement repeatability", "Standard deviation of placement error", "\u2264 0.5 mm"],
         ["Cycle time", "One full station sequence", "Record and report"],
     ],
     [5.0, 6.6, 3.4]),

    ("h2", "4.7 Preliminary Observations and Status"),
    ("p",
     "In the twin, the detector picked the cross marker in every frame tested and the centroid "
     "was stable from frame to frame. The controller reduced the lateral error monotonically "
     "inside the capture range and saturated the step beyond 1 mm. The focus metric produced a "
     "clear peak, as in Figure 3-9, and the coarse-to-fine search found it at most of the "
     "positions tried. These observations show that the logic works under twin conditions. They "
     "say nothing yet about the accuracy of the machine."),
    ("p",
     "On the hardware, the chassis is assembled, the motors are mounted and the couplings turn "
     "the knobs freely by hand. The camera is mounted and parfocal with the eyepieces. What "
     "remains is the closed-loop commissioning: pixel-scale calibration, gain tuning and the "
     "three test matrices. Their results will be added to this chapter when the campaign "
     "finishes."),

    ("h2", "4.8 Engineering Evaluation"),
    ("h3", "4.8.1 Cost Analysis"),
    ("p",
     "Two parts set the price: the microscope and the precision stage. The budget was EGP "
     "28,301.78 and the expenditure EGP 29,814.99, an overrun of EGP 1,513.21 or 5.3%, caused "
     "by shipping, currency movement and one substituted optical target. Table 4-5 gives the "
     "breakdown by vendor group."),
    ("table", "t4-5", "Table 4-5: Cost summary by vendor group",
     ["Vendor group", "Scope", "Budget (EGP)", "Actual (EGP)"],
     [
         ["UGE", "Bearings", "182.40", "182.40"],
         ["Makers", "Lead screws and small steppers", "765.50", "765.50"],
         ["Ampere", "Stepper drivers", "376.20", "376.20"],
         ["Future", "Rods, linear bearings, belts", "1,892.40", "1,892.40"],
         ["RAM", "NEMA 17 motors, shields, ESP32, switches", "4,583.94", "4,583.94"],
         ["Optics and precision motion", "Microscope, stage, targets, pump, couplings", "20,501.34", "22,014.55"],
         ["Total", "", "28,301.78", "29,814.99"],
     ],
     [3.6, 7.2, 2.1, 2.1]),
    ("p",
     "Optics and precision motion take about 72% of the budget; the electronics and the frame "
     "take the rest. That split is normal for a precision instrument, where the mechanical and "
     "optical references dominate and the control hardware is cheap. A monocular microscope "
     "with a smaller camera would cut the largest line, at the cost of the visual inspection "
     "path."),
    ("p",
     "An entry-level manual mask aligner is quoted in the tens of thousands of US dollars and "
     "an industrial scanner costs several orders of magnitude more. This platform is not their "
     "equal: smaller field, lower resolution, no cleanroom enclosure. The economic claim is "
     "only that a laboratory can have a motorised, instrumented alignment station for about EGP "
     "30,000. Running cost is small, under 60 W with consumables limited to targets, resist, "
     "developer and the occasional lamp. The real recurring cost is operator time, which is "
     "what the automation is meant to reduce."),

    ("h3", "4.8.2 Environmental Impact"),
    ("p",
     "At 60 W and a 20% duty cycle the platform uses roughly 105 kWh a year, which is minor "
     "next to the embodied carbon of the microscope, the stage and the circuit boards. The "
     "chemical burden belongs to the process rather than the machine: resist solvents, "
     "developer and cleaning agents need the fume extraction and disposal procedure described "
     "in the operating instructions. The platform itself produces no chemical waste."),
    ("p",
     "End of life is an electronic-waste problem. The microscope, stage, controller and camera "
     "are separate modules that can be replaced or reused, the aluminium is recyclable and the "
     "MDF is combustible but biodegradable. The boards need specialist recycling. A take-back "
     "scheme would help but is outside the prototype."),

    ("h3", "4.8.3 Manufacturability"),
    ("p",
     "The chassis and brackets are laser-cut MDF and the motion and optical parts are catalogue "
     "items, so the build needs hand tools and a multimeter and no machining or welding. The "
     "limits are tolerance stack-up and compliance. The laser kerf is about 0.2 mm and "
     "accumulates across stacked plates, and the motor mounts flex slightly under belt pull and "
     "add a small angular error. A production version would use machined aluminium plates and "
     "dowel pins."),
    ("p",
     "The architecture scales without a software change: a larger stage, a stiffer frame and a "
     "better camera are mechanical and optical substitutions. Cost is the constraint, because "
     "the stage and objective rise faster than the electronics."),

    ("h3", "4.8.4 Ethics"),
    ("p",
     "The main obligation is honest reporting. Simulation behaviour and hardware performance "
     "are kept apart throughout this thesis, and preliminary observations are never presented "
     "as measured accuracy. Safety obligations are met through guarding, interlocks and "
     "protective equipment. Camera images stay on the local machine and are not sent to "
     "external services."),
    ("p",
     "A low-cost lithography tool can be used for teaching and prototyping, and also for "
     "counterfeit or restricted work. The project documents what the platform can and cannot "
     "do and leaves responsibility with the operator and the institution, which is the position "
     "taken for any general-purpose fabrication tool."),

    ("h3", "4.8.5 Social and Political Impact"),
    ("p",
     "Affordable microfabrication widens access to hands-on teaching, lets small firms "
     "prototype without sending designs abroad, and builds local skill in precision "
     "engineering. Publishing the design, the cost and the failure modes is part of that, "
     "because another team can reproduce and improve the platform."),
    ("p",
     "Lithography equipment is export-controlled in some jurisdictions, and the line between a "
     "laboratory tool and a production tool is not always clear. This is a laboratory tool: "
     "small field, visible-light source, no production qualification. Dissemination should "
     "still respect the applicable rules and the vendors' intellectual property."),

    ("h3", "4.8.6 Health and Safety"),
    ("p",
     "Five hazard groups were identified: optical, chemical, mechanical, electrical and "
     "ergonomic. Controls follow the usual hierarchy, from elimination and engineering "
     "controls down to procedure and protective equipment. The enclosure and interlock keep "
     "hands out of the moving stage, fume extraction removes solvent vapour, the emergency stop "
     "and limit switches are hard-wired, and the working height is set for seated operation. "
     "Table 4-6 summarises the assessment."),
    ("table", "t4-6", "Table 4-6: Risk assessment and controls",
     ["Hazard", "Severity", "Likelihood", "Control"],
     [
         ["UV/blue light exposure", "Medium", "Medium", "Enclosure, interlock, safety glasses, signage"],
         ["Photoresist/developer contact", "Medium", "Medium", "Gloves, fume extraction, MSDS, spill kit"],
         ["Moving stage pinch point", "Medium", "High", "Guard, limit switches, emergency stop, soft limits"],
         ["Robot collision", "High", "Low", "Guarded workspace, safe stop, speed limit"],
         ["Electrical shock", "High", "Low", "Earthing, fused supply, lockable isolator, RCD"],
         ["Ergonomic strain", "Low", "Medium", "Working height, reach, anti-fatigue mat"],
         ["Vacuum loss / dropped wafer", "Low", "Medium", "Pressure switch, interlock, catch tray"],
     ],
     [4.4, 2.2, 2.4, 6.0]),

    ("h3", "4.8.7 Sustainability"),
    ("p",
     "Energy use is low and dominated by the illuminator; the drivers are duty-cycled. "
     "Materials are a mix of recyclable aluminium, biodegradable MDF and electronics that need "
     "specialist recycling. The strongest attribute is maintainability: a failed module is "
     "replaced rather than the whole instrument, which also lowers the cost of ownership. A "
     "full life-cycle assessment is beyond this work, but fewer custom parts, standard "
     "fasteners and a documented disassembly procedure would all improve it."),

    ("h2", "4.9 Limitations and Threats to Validity"),
    ("p",
     "The twin models kinematics and the camera, not friction, backlash, vibration or "
     "aberration. A controller that converges in simulation can oscillate on the bench, and a "
     "detector that is robust on synthetic frames can fail on a real one. The twin is therefore "
     "treated as a development tool only, and every performance claim requires an independent "
     "hardware measurement."),
    ("p",
     "The pixel scale depends on magnification, camera focus and object distance, and drift in "
     "any of them biases the estimate. Calibration is repeated at the start of each session and "
     "the state is stored with each measurement."),
    ("p",
     "The calibration wafer is flat with a high-contrast marker. A device wafer may be "
     "reflective, curved or partly covered with resist. The contrast and texture levels in the "
     "test matrix cover part of that range, not all of it."),
    ("p",
     "The AI layer is designed and its data pipeline exists, but it has not run on hardware. "
     "Any claim about its benefit is architectural. Section 3.6.4 and the experiments above "
     "define what would have to be measured to turn that into a result."),
]
