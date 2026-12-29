# DroneDiscover project notes

DroneDiscover was developed as a five-member collaborative university project.

The project presentation describes a drone-assisted urban monitoring concept using aerial imagery, computer vision, and 3D-scanning ideas to identify visual anomalies in urban areas.

## Available prototypes

- `camdetect.py`: HOG feature extraction and a Linear SVM classifier for garbage detection from camera frames.
- `drone_camera.py`: Flask camera-stream prototype integrating OpenCV and a YOLO/PyTorch detection backend.

These are separate prototype components, not a fully integrated production system.

## Assets needed to run

The code references external files that are not included in the repository, including `models.dat`, `static/final_model.pt`, YOLO `models/` and `utils/` modules, and Flask templates. Add compatible trained weights and project files before running.

## Team contribution

This was a collaborative project by five students. Individual task ownership is not stated because it has not been independently confirmed.
