"""Chapter Two — Literature Survey and Background."""

BLOCKS = [
    ("h1", "LITERATURE SURVEY AND BACKGROUND", "Chapter Two"),

    ("h2", "2.1 Photolithography and Microfabrication"),
    ("p",
     "Photolithography transfers a pattern in parallel. A resist-coated substrate is exposed to "
     "a modulated light field and developed, so that the solubility of the exposed or unexposed "
     "regions changes; the relief image then masks an etch, a deposition or a lift-off. The "
     "process entered semiconductor manufacturing in the 1950s and has been refined since, from "
     "contact printing to projection and then to extreme ultraviolet [3], [7]. A single layer "
     "runs through cleaning, adhesion promotion, spin coating, soft bake, alignment and "
     "exposure, post-exposure bake, development and inspection. Madou [1] and Rai-Choudhury [8] "
     "cover the chemistry and mechanics of these steps; Sze and Ng [2] connect them to device "
     "behaviour."),
    ("p",
     "Resolution in a projection system is usually written with the Rayleigh criterion,"),
    ("eq", "R = k\u2081 \u03bb / NA", "(2.1)"),
    ("p",
     "where \u03bb is the wavelength, NA the numerical aperture and k\u2081 a process factor that "
     "captures illumination and resist choices [3], [4]. The depth of focus is approximately"),
    ("eq", "DOF = k\u2082 \u03bb / NA\u00b2", "(2.2)"),
    ("p",
     "so a larger aperture buys resolution at the cost of focus margin. That trade-off is why "
     "autofocus matters even in a simple tool. Resolution enhancement techniques such as "
     "phase-shifting masks and optical proximity correction are reviewed by Wong [5], and the "
     "manufacturing context is given by Doering and Nishi [6]."),
    ("p",
     "Industrial tools work at 365 nm, 248 nm, 193 nm and, most recently, 13.5 nm. A benchtop "
     "system cannot reproduce any of these conditions; it uses a microscope objective with a "
     "visible or near-UV source and operates in contact or proximity mode. Its resolution is set "
     "by diffraction and contact quality rather than by the illumination system, which still "
     "leaves the micrometre range used in microfluidics, stencils and prototype optics. The "
     "design problem is therefore repeatable alignment and focus at a modest resolution, not the "
     "smallest possible feature."),
    ("p",
     "Maskless exposure is the main alternative for prototyping: a digital micromirror device or "
     "a scanned laser writes the pattern directly, so the mask cost disappears and the pattern "
     "can change between exposures. Maskless tools still need the substrate aligned and focused, "
     "and they add a data path that must stay synchronised with the motion system. This project "
     "keeps the exposure mechanism outside the control architecture so that a maskless head can "
     "be added later."),
    ("fig", "placeholder", "Figure 2-1: Wafer alignment and overlay concept",
     "A two-panel diagram. Panel (a) shows a substrate with a previously defined layer and an incoming mask pattern, with the overlay offset exaggerated. Panel (b) shows the corresponding camera image of an alignment mark, with the optical axis and the mark centre marked, and the lateral and angular errors labelled. Use black and white line art."),

    ("h2", "2.2 Wafer Alignment and Overlay Metrology"),
    ("p",
     "Overlay is the vector difference between a feature in the current layer and the same "
     "feature in the layer below. It decomposes into translation, rotation, magnification and "
     "higher-order distortion. On a rigid, flat substrate with a stacked stage, translation, "
     "yaw and focus dominate, and the residual after correction is set by stage repeatability "
     "and by the noise of the image estimate."),
    ("p",
     "Industrial alignment sensors use diffraction, interference or moir\u00e9 effects to reach "
     "sub-nanometre repeatability [6], but they are built into the scanner and are not available "
     "as parts. Vision-based alignment is the practical alternative for a benchtop tool because "
     "the microscope is already there. Its accuracy depends on marker contrast, illumination "
     "stability, the pixel-to-metre calibration and the estimator. Normalised cross-correlation "
     "is robust when the marker appearance is known [10], [11]; thresholding with contour "
     "moments is robust for a high-contrast shape on a plain background [12], [13]; "
     "scale-invariant features help when the marker is textured but are heavier and less "
     "repeatable at the sub-pixel level [15]."),
    ("p",
     "Sub-pixel estimation bridges pixel-level detection and micrometre alignment. The centroid "
     "of a binary shape follows directly from its moments and is accurate to a fraction of a "
     "pixel when the segmentation is unbiased. Phase correlation reaches hundredths of a pixel "
     "on textured images [16], [17]. A moment-based centroid is the sensible starting point for "
     "a low-cost tool, with a Fourier or interpolation refinement added when the residual "
     "approaches the pixel scale."),
    ("p",
     "Marker geometry matters too. A cross has a well-defined centroid and an orientation that "
     "can be recovered from its second moments; a circle gives a stable centre but no angle; a "
     "grating gives high sensitivity but needs matched illumination and a more complex "
     "estimator. The system described here uses a 1.2 mm cross because it supports both "
     "centring and yaw and can be patterned with the same process as the device layer. Table 2-1 "
     "compares the options."),
    ("table", "t2-1", "Table 2-1: Comparison of alignment approaches for a benchtop platform",
     ["Approach", "Principle", "Typical strength", "Main limitation"],
     [
         ["Manual visual alignment", "Operator centres the mark by eye", "No additional hardware", "Operator-dependent, slow, not repeatable"],
         ["Template matching", "Normalized cross-correlation with a stored patch", "Robust to clutter, simple to implement", "Sensitive to scale and rotation; pixel-level unless refined"],
         ["Threshold and centroid", "Otsu segmentation followed by image moments", "Fast, sub-pixel centroid, works with high-contrast marks", "Sensitive to illumination and to partial occlusion"],
         ["Hough transform", "Voting for parametric shapes such as circles", "Robust to partial edges, gives radius and centre", "Computationally heavier; parameter-sensitive"],
         ["Phase correlation", "Peak of the cross-power spectrum", "Sub-pixel translation with global illumination change", "Requires texture; limited rotation range"],
         ["Diffraction / moir\u00e9", "Interference between periodic targets", "Nanometre-level sensitivity", "Complex optics and calibration; high cost"],
     ],
     [3.2, 4.6, 4.0, 3.2]),

    ("h2", "2.3 Autofocus in Optical Lithography"),
    ("p",
     "Focus is the axial counterpart of alignment. A scanner measures substrate height with an "
     "optical or capacitive sensor and moves the stage or the lens to keep the image plane "
     "inside the depth of focus. On a microscope the operator does the same thing with the fine "
     "focus knob, judging sharpness by eye. The judgement is subjective, and it changes with "
     "sample texture, illumination and fatigue."),
    ("p",
     "Autofocus replaces the eye with a scalar function of the image that peaks at focus. "
     "Defocus acts as a low-pass filter, so high-frequency content is maximised in focus. The "
     "variance of the Laplacian is the simplest member of that family [18], [19]:"),
    ("eq", "S(I) = Var(\u2207\u00b2I)", "(2.3)"),
    ("p",
     "where \u2207\u00b2 is the discrete Laplacian and the variance is taken over a region of "
     "interest. Tenengrad uses squared gradient magnitude, Brenner uses squared differences at a "
     "fixed offset, and frequency-domain metrics use the energy in a high-frequency band. Pertuz "
     "et al. [19] compare more than thirty operators and find no universal winner; Laplacian "
     "variance performs well on sharp-edged images with moderate noise, which matches an "
     "alignment mark."),
    ("p",
     "The metric needs a search strategy. A full scan is robust but slow; a coarse-to-fine scan "
     "locates the peak with a large step and refines it with a small one; golden-section or "
     "Brent search converges in fewer samples when the metric is unimodal near focus [25]. "
     "Model-based methods fit a curve to the samples and estimate the peak analytically. Sun et "
     "al. [20] show that the search strategy can matter as much as the metric when the axial "
     "range is large and the signal is noisy."),
    ("p",
     "For a benchtop stage the axial range is limited by the fine-focus mechanism and the depth "
     "of field. A coarse scan followed by a fine scan is a reasonable compromise, and the "
     "previous focus position can be used as a prior when stepping across a wafer whose "
     "topography changes slowly. Table 2-2 compares the common metrics."),
    ("table", "t2-2", "Table 2-2: Comparison of focus metrics",
     ["Metric", "Definition", "Strength", "Limitation"],
     [
         ["Laplacian variance", "Variance of the discrete Laplacian", "Simple, fast, sensitive to sharp edges", "Noise-sensitive; depends on texture"],
         ["Tenengrad", "Sum of squared gradient magnitudes", "Robust to illumination changes", "Requires threshold selection"],
         ["Brenner", "Squared difference of pixels at a fixed offset", "Low computational cost", "Sensitive to the choice of offset"],
         ["Frequency-domain energy", "Energy in a high-frequency band", "Directly tied to the optical transfer function", "Requires an FFT; slower"],
         ["Wavelet", "Energy of diagonal detail coefficients", "Multi-scale, robust to noise", "More parameters to tune"],
     ],
     [3.4, 5.0, 3.6, 3.0]),

    ("h2", "2.4 Machine Vision for Precision Positioning"),
    ("p",
     "The perception layer turns an image into a physical error. Its accuracy is bounded by the "
     "optics, the sensor, the illumination and the estimator. The pixel scale comes from imaging "
     "a target of known size: if a feature of width W covers w pixels, then"),
    ("eq", "s = W / w", "(2.4)"),
    ("p",
     "and a displacement of \u0394p pixels is s\u0394p in metres. The scale has to be measured at "
     "the magnification and camera setting used for alignment, because zoom and focus change the "
     "effective magnification. A telecentric lens would remove the dependence on object "
     "distance, but it is expensive and is not used here; the residual sensitivity to defocus is "
     "treated as an error source in Chapter Four."),
    ("p",
     "Segmentation follows. Otsu's method [12] picks the threshold that maximises between-class "
     "variance, which works when marker and background form two modes. Contour extraction [13] "
     "gives the boundary, and the image moments give area, centroid and orientation:"),
    ("eq", "x\u0304 = M\u2081\u2080 / M\u2080\u2080,   y\u0304 = M\u2080\u2081 / M\u2080\u2080", "(2.5)"),
    ("p",
     "The Hough transform [14] handles circular features such as the wafer edge; it tolerates "
     "partial occlusion at the cost of computation and sensitivity to its accumulator "
     "thresholds. Illumination is the usual weak point in a low-cost system. A change in source "
     "intensity shifts the Otsu threshold and biases the segmented area, and a change in "
     "incidence angle shifts the shadow. The design therefore uses a diffused, current-controlled "
     "illuminator and records the illumination setting with every measurement."),

    ("h2", "2.5 Robotic Wafer Handling"),
    ("p",
     "A lithography station sits inside a flow of substrate transfer between cassettes, coaters, "
     "exposure tools, developers and inspection stations. SCARA arms are common for this because "
     "they are compact and stiff in the horizontal plane; a vertical carriage provides the lift, "
     "and a vacuum end effector holds the wafer [23], [24]."),
    ("p",
     "For link lengths l\u2081 and l\u2082 and joint angles \u03b8\u2081 and \u03b8\u2082, the "
     "end-effector position is"),
    ("eq", "x = l\u2081cos\u03b8\u2081 + l\u2082cos(\u03b8\u2081+\u03b8\u2082),   y = l\u2081sin\u03b8\u2081 + l\u2082sin(\u03b8\u2081+\u03b8\u2082)", "(2.6)"),
    ("p",
     "and the Jacobian that maps joint rates to Cartesian rates is"),
    ("eq", "J = \u2202(x, y) / \u2202(\u03b8\u2081, \u03b8\u2082)", "(2.7)"),
    ("p",
     "whose entries follow by differentiating Equation (2.6). When the arm is non-redundant and "
     "the Jacobian is invertible, a Cartesian correction \u0394p becomes \u0394\u03b8 = "
     "J\u207b\u00b9\u0394p. Near a singularity, or when a damped correction is wanted, the "
     "pseudoinverse J\u207a = J\u1d40(JJ\u1d40)\u207b\u00b9 is used instead [23]; it also gives a "
     "least-squares solution when the measured offset is noisy."),
    ("p",
     "Vacuum handling has its own failure modes. Suction must be established before the lift and "
     "released only after the wafer has landed, and the vacuum must be monitored so that a lost "
     "grip stops the motion instead of dropping the wafer. In simulation the grip is a detachable "
     "joint; in hardware it is a pressure switch and a solenoid valve. Performance is judged "
     "with the pose and path metrics of ISO 9283 [39], reduced here to pick-and-place success "
     "rate, placement repeatability and cycle time."),

    ("h2", "2.6 Artificial Intelligence and Industry 4.0"),
    ("p",
     "Industry 4.0 describes the coupling of cyber-physical systems, industrial networking, edge "
     "computing and data-driven decisions in manufacturing [29], [30]. A machine becomes a source "
     "of data as well as a mechanical asset. The digital twin is the central construct: a virtual "
     "model kept consistent with the asset and used for simulation, monitoring and control [31], "
     "[32]."),
    ("p",
     "In semiconductor manufacturing the data layer is standardised by SEMI. SECS/GEM (SEMI E30) "
     "defines communication between equipment and host, OPC UA (IEC 62541) provides a "
     "service-oriented information model [36], [40], and SEMI E10 quantifies reliability and "
     "maintainability [35]. A benchtop tool does not need the full complexity of these standards, "
     "but a data model designed with them in mind avoids a rewrite when the tool is connected to "
     "a laboratory line."),
    ("p",
     "Learning enters at two levels. At the perception level a model maps image features to a "
     "correction vector; at the process level it detects drift, predicts maintenance and "
     "classifies defects. Convolutional networks made the first level practical [27], [28], but "
     "they need labelled data, and labels need a reference measurement. The twin supplies "
     "synthetic images with known ground truth, and domain randomisation narrows the gap to real "
     "images. The design here is hybrid: the classical pipeline provides a deterministic estimate "
     "and labels, and the learned model corrects the residual that the classical pipeline leaves "
     "behind. A confidence measure decides which estimate the controller uses."),

    ("h2", "2.7 Standards and Their Relevance"),
    ("p",
     "The standards listed in the front matter informed the design. Table 2-3 extracts the "
     "clauses with a direct design consequence; the list is a design reference, not a claim of "
     "certification."),
    ("table", "t2-3", "Table 2-3: Standards with a direct design consequence",
     ["Standard", "Design consequence in this project"],
     [
         ["ISO 14644-1", "The enclosure and filtration are specified for a Class 7 (ISO 7) environment; particle-generating materials are kept outside the optical path."],
         ["SEMI S2", "The hazard analysis covers UV exposure, chemical contact, electrical energy and ergonomic access; the result is the interlock and signage scheme."],
         ["SEMI S8", "The working height and the reach to the stage and microscope are set so that the operator can work without bending or over-reaching."],
         ["IEC 60204-1", "The controller enclosure uses protective earthing, a lockable isolator and a category-0 emergency stop."],
         ["ISO 10218-1/2", "The handling cell uses limit switches, a safe stop and a guarded workspace; the robot cannot enter the operator zone while powered."],
         ["ISO 9283", "The handling experiments report pose repeatability and path repeatability using the definitions of this standard."],
         ["SEMI E10", "Uptime, mean time between failures and mean time to repair are recorded during the experimental campaign."],
         ["SEMI E30 / IEC 62541", "The data model exposes state, measurement and command variables in a structured, self-describing form."],
         ["ISO 5725", "The alignment experiments use repeated measurements and report trueness and precision separately."],
     ],
     [4.2, 10.8]),

    ("h2", "2.8 Gap Analysis and Positioning of the Present Work"),
    ("p",
     "The literature splits into two worlds. Industrial lithography has excellent alignment, "
     "focus and handling but is priced and housed out of reach of small laboratories. Benchtop "
     "lithography is accessible but manual, and it produces almost no quantitative record. "
     "Nothing in between closes the alignment and focus loops automatically on a budget of a few "
     "tens of thousands of Egyptian pounds."),
    ("p",
     "This work fills that gap by combining four elements that are usually separate: a motorised "
     "manual stage, a microscope-based vision system, a closed-loop controller with a "
     "deterministic fallback, and a digital twin used for development and data generation. The "
     "contribution is integration and evaluation, not a new alignment principle. The project also "
     "states what it does not do: it does not claim industrial overlay, it does not replace a "
     "cleanroom, and it does not include a production-qualified exposure source."),
]
