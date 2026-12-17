"""Chapter One — Introduction."""

BLOCKS = [
    ("h1", "INTRODUCTION", "Chapter One"),

    ("h2", "1.1 Background and Motivation"),
    ("p",
     "Microfabrication produces structures with dimensions of a few micrometres on a "
     "substrate. It supports the semiconductor industry and also MEMS, microfluidics, "
     "diffractive optics and laboratory-on-chip devices. Optical lithography is the step "
     "that defines the pattern: a photosensitive polymer is exposed through a mask or by a "
     "projected beam, and the exposed areas are developed to leave a mask for etching or "
     "deposition."),
    ("p",
     "Three quantities decide whether an exposure lands correctly on the layer below it: the "
     "lateral offset in X and Y, the rotation of the substrate about the optical axis, and the "
     "focal position. An industrial scanner measures all three continuously with "
     "interferometers, alignment sensors and focus sensors, and holds overlay in the "
     "nanometre range. The tool that does this costs millions of dollars and needs a "
     "cleanroom."),
    ("p",
     "A benchtop mask aligner or a microscope-based exposure attachment costs a few thousand "
     "dollars and fits on a laboratory bench. The trade-off is that the operator supplies the "
     "measurement. The wafer is moved with four knobs while the operator watches through an "
     "eyepiece, judges focus by eye, and locks the stage without shifting it. Two operators "
     "performing the same alignment rarely agree within ten micrometres, and neither can say "
     "afterwards how the result was reached."),
    ("p",
     "The microscope image already carries the information needed to close the loop. The "
     "centroid of a wafer marker gives the lateral offset, the orientation of the marker gives "
     "the yaw error, and the sharpness of the image peaks at focus. This project motorises a "
     "manual four-axis stage, reads those three quantities from a camera, and moves the stage "
     "until the errors fall below tolerance. The same platform is modelled as a digital twin, "
     "which is used to develop and test the control logic before the hardware is available."),

    ("h2", "1.2 Problem Statement"),
    ("p",
     "Manual benchtop lithography is limited by the operator. Alignment and focus are adjusted "
     "by eye, the size of a correction is guessed rather than computed, and the process leaves "
     "no record that could be used for quality control or training. The result is slow, "
     "operator-dependent and difficult to repeat."),
    ("p",
     "This project addresses that gap: convert a manual microscope alignment station into a "
     "closed-loop instrument using a low-cost motorised stage, a camera, an embedded motion "
     "controller and a vision-based estimation layer, at a cost a university laboratory can "
     "justify. The target is a lateral alignment error of about ten micrometres with five "
     "micrometres of repeatability, automatic focus, and a logged record of every correction."),

    ("h2", "1.3 Project Objectives"),
    ("p",
     "The work is organised around the following objectives."),
    ("bullet",
     "Design a benchtop platform that motorises the X, Y, Z and yaw knobs of a commercial "
     "manual trimming stage while keeping manual adjustment possible."),
    ("bullet",
     "Integrate a trinocular microscope, a digital camera and a controlled illuminator so that "
     "wafer markers are imaged reproducibly."),
    ("bullet",
     "Build an embedded controller from an ESP32, stepper drivers, limit switches and an "
     "emergency stop, with a simple command interface to the host computer."),
    ("bullet",
     "Implement a vision pipeline that detects alignment markers, estimates lateral and angular "
     "error, locates the wafer and measures focus quality."),
    ("bullet",
     "Design a closed-loop controller that turns those estimates into bounded stage moves and "
     "stops when the residual error is within tolerance."),
    ("bullet",
     "Add a learned residual model trained on synthetic images, with the classical pipeline "
     "kept as a fallback and as the source of labels."),
    ("bullet",
     "Model the station and a SCARA wafer-handling cell as a digital twin for development, "
     "data generation and operator training."),
    ("bullet",
     "Define the test matrices, metrics and acceptance criteria that will be used to evaluate "
     "the platform once the hardware campaign is complete."),

    ("h2", "1.4 Scope and Deliverables"),
    ("p",
     "The scope is a single benchtop station that performs alignment, autofocus and "
     "pattern-exposure preparation for substrates up to 50 mm. A simulation model of a larger "
     "handling cell shows how the same substrate would move between coating, exposure, "
     "development and inspection stations. The project does not attempt to match industrial "
     "resolution, overlay or throughput; it targets the accuracy class that is useful for "
     "prototyping, teaching and microfluidic work, and it states where that class ends."),
    ("p",
     "The deliverables are the assembled platform, the perception, control and twin software, "
     "and the documentation: this thesis, the bill of materials, the wiring and assembly "
     "drawings, and the experimental protocol. Table 1-1 gives the status of each item at the "
     "time of writing."),
    ("table", "t1-1", "Table 1-1: Project deliverables and status",
     ["Deliverable", "Description", "Status"],
     [
         ["Mechanical platform", "Laser-cut MDF chassis, motor mounts, coupling adapters, assembled four-axis stage", "Fabricated and partly assembled"],
         ["Optical subsystem", "Trinocular microscope, camera adapter, illumination, calibration targets", "Components procured; integration in progress"],
         ["Embedded controller", "ESP32, CNC shield, stepper drivers, limit switches, emergency stop", "Designed; firmware in progress"],
         ["Perception pipeline", "Marker detection, wafer localisation, focus metric, calibration", "Prototype implemented and tested in simulation"],
         ["Control layer", "Closed-loop alignment, autofocus and yaw correction", "Design complete; commissioning pending"],
         ["AI layer", "Learned residual estimation and anomaly detection", "Architecture defined; dataset generation in progress"],
         ["Digital twin", "Stage, camera, wafer and SCARA handling cell", "Implemented and used for development"],
         ["Evaluation framework", "Test matrices, metrics and acceptance criteria", "Defined in Chapter Four"],
     ],
     [4.0, 8.0, 3.0]),

    ("fig", "placeholder", "Figure 1-1: The conventional photolithography process chain, from substrate cleaning to development and inspection",
     "A horizontal process-flow diagram with seven labelled blocks: substrate cleaning, photoresist spin coating, soft bake, alignment and exposure, post-exposure bake, development, and inspection. Use simple icons and arrows, black and white, suitable for print."),

    ("h2", "1.5 Significance and Industry 4.0 Context"),
    ("p",
     "Closing the loop buys two things. A measured correction takes the operator's eye out of "
     "the result, and the residual becomes a number that can be compared between runs. Every "
     "frame, estimate and move is also logged, which makes drift visible, failures easier to "
     "diagnose, and training data available from the machine's own history."),
    ("p",
     "The logged data is also what connects a benchtop tool to Industry 4.0. A connected "
     "machine publishes its state, accepts recipes and can be simulated before a change is "
     "made. The twin is a first step, and the data model is written so that it can later be "
     "exposed through OPC UA or SECS/GEM without rewriting the application."),
    ("p",
     "There is also a local argument. Being able to pattern a wafer in-house shortens the cycle "
     "between an idea and a tested device, and it costs far less than sending every iteration to "
     "an external fabrication service. The platform is not a cleanroom replacement, but for "
     "teaching, microfluidics and early device validation it removes a real bottleneck."),

    ("h2", "1.6 Thesis Organization"),
    ("p",
     "Chapter Two reviews photolithography, alignment metrology, autofocus, machine vision, "
     "robotic handling and Industry 4.0, and identifies the gap this project fills. Chapter "
     "Three presents the design, split into mechanical, optical, electronic, perception, "
     "control, software and handling subsystems. Chapter Four defines the testbed, the "
     "experiments, the metrics and the engineering analyses. Chapter Five concludes and lists "
     "the remaining work."),
]
