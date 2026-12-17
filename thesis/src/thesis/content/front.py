"""Front matter: cover metadata, abstract, acronyms, standards, constraints."""

META = {
    "title": "BENCHTOP LITHOGRAPHY SYSTEM FOR FAST PROTOTYPING",
    "subtitle": "A Robotic Microfabrication Tool Based on AI and Industry 4.0",
    "department": "Department of Computer Engineering",
    "date": "November 2026",
    "students": [
        ("Zeyad Yousef Mohamed Abd Elfadeil Shaban", "221004741"),
        ("Ahmed Ayman Abd Al Haleem", "221005238"),
        ("Ahmed Tamer Mohamed Amin Shaaban", "221005802"),
        ("Ahmed Mohamed Shawky", "22100xxxx"),
        ("Mazen Belal", "22204168"),
        ("Ahmed Hesham", "22100xxxx"),
    ],
    "supervisors": ["Dr. Amr Bayoumi", "Dr. Ahmed Abd Rabou"],
    "abstract": [
        "Optical lithography remains tied to industrial cleanrooms, but benchtop mask aligners "
        "and maskless exposure tools have widened access for universities and small "
        "laboratories. Their alignment and focusing stages are still operated by hand, so the "
        "result depends on the operator's skill and eyesight and is hard to repeat. This "
        "project builds a benchtop lithography system that automates wafer alignment, "
        "autofocus and wafer transfer. A motorised four-axis stage is driven at its micrometer "
        "knobs by stepper motors under an ESP32 controller. A trinocular microscope and USB "
        "camera provide the image, from which Otsu thresholding and contour moments give the "
        "lateral offset, second moments give the yaw, and Laplacian variance gives the focus "
        "quality. A bounded proportional controller turns the estimates into stage "
        "corrections, and a SCARA handling cell sequences transfer between process stations. "
        "The perception and control code was developed against a digital twin before the "
        "hardware was assembled. The thesis covers the requirements, the mechanical and "
        "electronic design, the perception and control method, and the evaluation protocol; "
        "the hardware campaign is ongoing.",
    ],
}

ACRONYMS = [
    ("AASTMT", "Arab Academy for Science, Technology and Maritime Transport"),
    ("AI", "Artificial Intelligence"),
    ("API", "Application Programming Interface"),
    ("BOM", "Bill of Materials"),
    ("CAD", "Computer-Aided Design"),
    ("CMOS", "Complementary Metal-Oxide-Semiconductor"),
    ("CNC", "Computer Numerical Control"),
    ("CPS", "Cyber-Physical System"),
    ("DLP", "Digital Light Processing"),
    ("DOF", "Depth of Field"),
    ("FOV", "Field of View"),
    ("FSM", "Finite-State Machine"),
    ("HMI", "Human-Machine Interface"),
    ("IIoT", "Industrial Internet of Things"),
    ("IoT", "Internet of Things"),
    ("LED", "Light-Emitting Diode"),
    ("MCU", "Microcontroller Unit"),
    ("MDF", "Medium-Density Fibreboard"),
    ("MEMS", "Micro-Electromechanical Systems"),
    ("ML", "Machine Learning"),
    ("MTF", "Modulation Transfer Function"),
    ("NA", "Numerical Aperture"),
    ("OPC UA", "Open Platform Communications Unified Architecture"),
    ("PCB", "Printed Circuit Board"),
    ("PID", "Proportional-Integral-Derivative"),
    ("PLC", "Programmable Logic Controller"),
    ("PV", "Photovoltaic"),
    ("RGB", "Red-Green-Blue"),
    ("RMS", "Root Mean Square"),
    ("ROI", "Region of Interest"),
    ("SCARA", "Selective Compliance Assembly Robot Arm"),
    ("SECS/GEM", "SEMI Equipment Communications Standard / Generic Equipment Model"),
    ("SEMI", "Semiconductor Equipment and Materials International"),
    ("Si", "Silicon"),
    ("TNR", "Times New Roman"),
    ("UI", "User Interface"),
    ("USB", "Universal Serial Bus"),
    ("UV", "Ultraviolet"),
    ("VAT", "Value-Added Tax"),
]

STANDARDS = [
    ("ISO 14644-1", "Classification of air cleanliness by particle concentration",
     "Defines the cleanroom class in which the benchtop tool would be operated and the particle limits that govern enclosure and filtration choices."),
    ("ISO 10218-1", "Robots and robotic devices — Safety requirements for industrial robots — Part 1: Robots",
     "Provides the safety principles applied to the SCARA handling cell, including emergency stop, limits, and protective stopping functions."),
    ("ISO 10218-2", "Robots and robotic devices — Safety requirements — Part 2: Robot systems and integration",
     "Guides the integration of the robot cell, safeguarding, and validation of the complete handling system."),
    ("ISO/TS 15066", "Collaborative robots — Safety requirements",
     "Informs the risk assessment for any future shared workspace between the operator and the handling robot."),
    ("IEC 60204-1", "Electrical equipment of machines — General requirements",
     "Defines the electrical design rules for the controller enclosure, earthing, emergency stop, and protective bonding."),
    ("IEC 61508", "Functional safety of electrical/electronic/programmable electronic safety-related systems",
     "Provides the functional-safety framework used to reason about fault detection and safe stopping of the motion axes."),
    ("SEMI S2", "Environmental, health, and safety guideline for semiconductor manufacturing equipment",
     "The principal equipment-level EHS reference for the exposure, chemical, and ergonomic hazards of the tool."),
    ("SEMI S8", "Safety guidelines for ergonomics engineering of semiconductor manufacturing equipment",
     "Guides the working height, reach, and visibility of the benchtop platform."),
    ("SEMI E10", "Specification for definition and measurement of equipment reliability, availability, and maintainability",
     "Defines the uptime and maintainability metrics that will be recorded during the experimental campaign."),
    ("SEMI E30", "Generic equipment model (GEM) for SECS-II communication",
     "Provides the Industry 4.0 communication model that the system architecture is designed to support."),
    ("ISO 9283", "Manipulating industrial robots — Performance criteria and related test methods",
     "Defines pose accuracy and repeatability tests adapted to the stage and handling robot."),
    ("ISO 5725", "Accuracy (trueness and precision) of measurement methods and results",
     "Governs the design of the alignment repeatability experiments and the treatment of measurement uncertainty."),
    ("IEC 62541", "OPC Unified Architecture",
     "Selected as the interoperability layer for future plant-level integration of the tool."),
    ("ISO 9001", "Quality management systems — Requirements",
     "Provides the process-oriented quality framework for design control and documentation."),
    ("ISO 14001", "Environmental management systems — Requirements",
     "Provides the framework for the environmental-impact assessment in Chapter Four."),
    ("ISO 45001", "Occupational health and safety management systems — Requirements",
     "Provides the framework for the hazard assessment and operator-safety measures."),
]

CONSTRAINTS = [
    ("Economic",
     "The bill of materials must stay near EGP 30,000, which rules out air-bearing stages, "
     "telecentric objectives and piezo actuators. The design uses a manual trimming stage "
     "driven at its knobs, stepper motors and a commodity microscope."),
    ("Environmental",
     "The tool uses electrical power, creates electronic waste at end of life, and the "
     "process involves resist solvents and developers. Idle power is minimised, modules are "
     "replaceable, and chemical handling follows a written procedure."),
    ("Manufacturability",
     "The chassis is laser-cut MDF with catalogue motion and optical parts, so it can be "
     "built in a university workshop. The cost is compliance, backlash and tolerance "
     "stack-up, analysed in Chapter Three."),
    ("Ethical",
     "Accuracy is reported honestly, simulation and hardware results are kept apart, and "
     "vision data stay local. The limits of the system are stated rather than hidden."),
    ("Social and political",
     "Affordable benchtop lithography widens access to microfabrication teaching and "
     "prototyping. It also raises questions of technology transfer, export control and "
     "responsible dissemination."),
    ("Health and safety",
     "Hazards are UV exposure, resist and developer vapour, moving axes, pinch points and "
     "mains electricity. Controls are an interlocked enclosure, emergency stop, fume "
     "extraction and a written procedure."),
    ("Sustainability",
     "Modules are replaceable and repairable, aluminium and MDF are recyclable, and "
     "consumables are minimised. Energy use is dominated by illumination and stepper "
     "drivers, both duty-cycled."),
]
