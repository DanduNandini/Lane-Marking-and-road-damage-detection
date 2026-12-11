ROAD IMAGE ANALYZER

WINDOWS: Install Python 3.10 or newer from python.org (check "Add Python to PATH"). Extract this folder, then double-click run_project.bat. The first run installs dependencies and requires internet; later runs reuse them. Upload a road image in the browser. Keep styles.py and the assets folder alongside app.py.

RESULTS: Green lines are estimated lane markings, not safe paths. Red boxes mark dark patches that MAY be damage, not confirmed potholes. If a lane cannot be reliably estimated, the app says so. Download the annotated image using the button.

LIMITATIONS: The supplied project had no trained model, labeled dataset, or validation images. This version uses OpenCV heuristics and cannot reliably distinguish potholes from shadows, stains, and road repairs. It can miss both damage and lanes. It cannot tell if crossing is safe and must never be used for driving or safety-critical decisions. For accurate pothole detection, obtain a properly trained and validated pothole model and representative test images.

The app runs locally after the initial installation and does not upload images to an external AI service.
