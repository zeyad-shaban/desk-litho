"""Chapter Five — Conclusion and Future Work."""

BLOCKS = [
    ("h1", "CONCLUSION AND FUTURE WORK", "Chapter Five"),

    ("h2", "5.1 Summary of the Work"),
    ("p",
     "The project turned a manual benchtop lithography station into an instrumented, "
     "closed-loop tool. The starting observation was simple: the optics and mechanics needed "
     "for micrometre-scale patterning are now affordable, but the skill needed to run them is "
     "not, and the operator is the least repeatable part of the process. The response was to "
     "move the judgement from the eyepiece to a camera and a controller, and to treat the "
     "microscope image as the primary sensor."),
    ("p",
     "Five subsystems make up the machine. The mechanical part drives a commercial four-axis "
     "trimming stage at its knobs and mounts it in a laser-cut MDF chassis that keeps the "
     "optical column separate from the moving platform. The optical part combines a trinocular "
     "microscope, a USB camera, a controlled illuminator and calibration targets. The "
     "electronic part uses an ESP32, a CNC shield and A4988 drivers, with limit switches and an "
     "emergency stop as independent safety layers. The perception part estimates lateral error "
     "from the marker centroid, yaw from the second moments and focus from the Laplacian "
     "variance. The control part closes the loop with a bounded proportional law, a "
     "coarse-to-fine focus search and a finite-state sequencer."),
    ("p",
     "Behind those sits the data layer. The digital twin of the station and of a SCARA handling "
     "cell was built before the hardware was assembled and was used to write and debug the "
     "perception and control code, to generate training data and to rehearse the process "
     "sequence. The same code runs against the twin and the machine, because only the device "
     "layer changes. The evaluation framework in Chapter Four defines the apparatus, the test "
     "matrices, the metrics and the acceptance criteria, together with the cost, environmental, "
     "ethical, safety and sustainability analyses. The hardware loop is still in commissioning, "
     "so that framework is a protocol rather than a set of results."),

    ("h2", "5.2 Contributions"),
    ("h3", "5.2.1 A Motorised Architecture for Manual Precision Stages"),
    ("p",
     "The platform adds closed-loop motion to a manual stage without modifying the stage. "
     "Motors drive the existing micrometer knobs through flexible couplings, so the fine screws "
     "still provide the resolution, the knobs can still be turned by hand when the drivers are "
     "off, and the conversion costs a set of motors, couplings and brackets. The same approach "
     "applies to the many manual alignment and inspection stages already in teaching "
     "laboratories, which is where most low-cost lithography is done [9]. Motorising a "
     "hand-designed mechanism has consequences, and they are part of the contribution: backlash "
     "must be compensated in software, driver current must be limited so that a jam stalls "
     "rather than damages the screw, and the machine must home at the start of every session to "
     "recover an absolute reference."),
    ("h3", "5.2.2 A Vision Stack with a Deterministic Core"),
    ("p",
     "Three of the four alignment degrees of freedom come from one image: lateral offset from "
     "the centroid, yaw from the central moments, and axial position from sharpness. The "
     "estimators are classical and cheap, which matters because they run inside the control "
     "loop on an ordinary laboratory computer [12], [13], [19]. The learned component is placed "
     "around this core, not in place of it. The classical pipeline always produces an estimate "
     "and supplies labels, while the network predicts the residual it leaves behind. The "
     "controller weights the two by their uncertainty, so an unreliable model lowers "
     "performance instead of safety. That arrangement is the practical answer to the data "
     "shortage that small instrumentation projects face."),
    ("h3", "5.2.3 A Simulation-First Development Method"),
    ("p",
     "The kinematics, camera, wafer map and process sequence were implemented before the "
     "hardware existed, and the same control code was then run against the machine. This "
     "avoided consuming wafers and chemicals while the logic was still wrong, gave labelled "
     "images for the learned component, and produced a training environment for operators. The "
     "method has a cost that is worth recording: the twin cannot reproduce friction, backlash, "
     "compliance or aberration, and integration exposed each of those as a wrong assumption. "
     "The corrections they forced are the information a later team needs to plan its own "
     "build."),
    ("h3", "5.2.4 An Evaluation Framework for Low-Cost Lithography Tools"),
    ("p",
     "Low-cost instruments are usually reported with a demonstration image rather than a "
     "measurement. The framework in Chapter Four instead specifies randomised test matrices, an "
     "independent measurement of the residual, explicit acceptance criteria and separate "
     "reporting of trueness and precision following ISO 5725 [39]. It also covers the "
     "engineering analyses a benchtop tool should document. Another team can adopt the matrices "
     "and definitions directly and compare its numbers with these once the campaign is "
     "complete."),

    ("h2", "5.3 Limitations"),
    ("p",
     "The campaign is not finished. The performance figures in this thesis are requirements and "
     "design targets supported by simulation, not verified specifications, and the reader "
     "should not read them as achieved values."),
    ("p",
     "The accuracy class is coarse: about ten micrometres lateral with a five-micrometre "
     "repeatability target, two to three orders of magnitude away from an industrial scanner. "
     "The limits are the stage screws, the compliance of the laser-cut frame, the camera pixel "
     "scale and the absence of a telecentric objective. The platform suits prototyping, "
     "teaching and microfluidics; it does not replace a mask aligner where overlay below a few "
     "micrometres matters."),
    ("p",
     "Imaging is not telecentric, so the scale depends on object distance and focus state. "
     "Calibration records the configuration and corrects a low-order distortion, but some "
     "sensitivity to defocus remains. The handling cell exists only in the twin, so its results "
     "describe a simulated system. The AI layer has not been trained on hardware images. The "
     "hazard assessment follows SEMI S2 and IEC 60204-1 in structure but is a design-stage "
     "review by the project team, not a certified one."),

    ("h2", "5.4 Future Work"),
    ("p",
     "The immediate task is to finish the campaign: calibrate the pixel scale at the operating "
     "magnification, tune the gains on the real stage where friction and backlash differ from "
     "the twin, and run the alignment, autofocus and handling matrices. Beyond that, better "
     "metrology is the clearest route to accuracy. A telecentric path, a through-the-lens focus "
     "sensor or encoders on the axes would remove the largest error sources and allow a "
     "repeatability in the low micrometres."),
    ("p",
     "The AI layer needs to move from design to measurement. The plan is to train the residual "
     "model on twin images with domain randomisation, fine-tune on a small set of hardware "
     "images with stage-derived ground truth, and then compare convergence and final accuracy "
     "against the classical pipeline alone. The next step after that is anomaly detection, so "
     "that a contaminated marker, a misloaded wafer or a drifting lamp is caught before the "
     "error grows [26], [27]. The physical handling cell is the other open item: vacuum end "
     "effector, pressure monitoring and a guarded workspace, so that the simulated sequence can "
     "be validated on hardware."),
    ("p",
     "A maskless exposure head would complete the process chain. A digital micromirror device "
     "or a projection path through the objective would turn an alignment station into a "
     "self-contained lithography tool, and maskless patterning is already established in "
     "prototyping because it removes mask cost and allows the pattern to change between "
     "exposures [21], [22]. The control architecture here is independent of the exposure "
     "mechanism, so the head can be added without redesigning the alignment and focus loops."),
    ("p",
     "For Industry 4.0, the data model already records every measurement, correction and state "
     "transition with a timestamp and an identifier. Exposing it through an OPC UA server would "
     "let a supervisory system read the equipment state, write recipes and receive events [37], "
     "[38]. Implementing the SECS/GEM state model of SEMI E30 [36] afterwards would allow the "
     "tool to join a pilot line without a custom driver. At that point the twin becomes the "
     "simulation counterpart of a connected asset, which is what the digital-twin literature "
     "means by the term [31], [33], [34]."),

    ("h2", "5.5 Concluding Remarks"),
    ("p",
     "The question behind the project was whether the judgement an operator makes through an "
     "eyepiece can be replaced by a camera and a controller built from parts a university can "
     "afford. At the level of architecture, the answer is yes: a manual stage can be motorised "
     "at its knobs, a microscope image can be turned into lateral, angular and axial error, a "
     "bounded controller can drive those errors down, and the whole system can be developed "
     "against a twin before the hardware exists. What is left is the measurement that will show "
     "how accurately and repeatably the physical machine performs."),
    ("p",
     "The wider point is not the accuracy figure the platform will reach. It is that precision "
     "instruments can be assembled from commodity parts when the design is organised around the "
     "information in the process rather than around the precision of the mechanism. The camera "
     "does not make the stage more accurate; it makes the stage's error visible, and therefore "
     "correctable. Together with an explicit data model and a simulation-first method, that is "
     "what lets a benchtop tool take part in the Industry 4.0 environment the rest of "
     "manufacturing is entering."),
]
