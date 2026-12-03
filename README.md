# DABINA Mobile V3.1.9
Upload all files to GitHub Pages root. Open index.html?v=3191 over HTTPS.
Sequential interface based on supplied reference; three desktop-style modes retained. All optical modes require O/28, CAL1/29, CAL2/30 and mode targets. Enter actual centre baseline, hold stationary, freeze reference. Arm future HH:MM:SS on both devices, same timezone and synchronized clocks. Keep foreground and screen awake. Load role records display video, not OCR. Save exports before closing.
Mobile detector is the existing threshold-based ArUco decoder, not desktop ECC; small/rotated/perspective targets may fail. Similarity calibration, provisional measurements, no validated NA reconstruction. Original video resolution and processed recording depend on browser. No physical Safari or synchronization validation.

V3.1.9: native-resolution detection, three threshold passes, local contrast decoding, unique one-bit correction, diagonal-intersection centre. No subpixel refinement; physical validation required.

## V3.2.1
Dedicated WhatsApp share buttons for Excel, original video, processed video and snapshots. Uses native file sharing; select WhatsApp manually. Download fallback retained. No change to optical engine.

V3.2.1: live origin axes at O/28, aligned with the existing marker-relative coordinate basis; hidden when O is missing or duplicated. Keep O fixed and upright for horizontal X and vertical Y. No measurement-engine change.

V3.3.1: scientific HTML report, sparse optical plots and screened sectional estimates. Generate after stop; no physical validation.

V3.3.1: Mode B nominal gauge length defaults to 250 mm; editable installation checks default to ±5 mm and ±1 degree. Freeze reference, check all eight pairs, then start. Actual calibrated lengths drive strain. Excel includes Geometry and Gauge_history sheets; report includes frozen geometry. Existing camera and metrological limitations remain.

V3.3.2: separate load readiness, persistent start errors, independent scheduler, missed-start unlock, fixed CAL pixel scale, relative stability threshold. Optical reference still mandatory. Live Safari not tested.

V3.3.3: live calibration diagnostics, automatic valid reference freeze on start/arm, current marker check, updated manifest. Five frames and 0.5% scale spread retained. Live Safari testing pending.
