# DroneDiscover

**Collaborative university project · Drone-assisted urban monitoring · Computer Vision**

DroneDiscover explores the use of drone imagery and computer-vision techniques to support urban monitoring by identifying visual issues such as improperly disposed waste and other urban anomalies.

The project was developed by a five-member student team. This repository documents the project concept and the prototype code currently available.

## Project overview

The original project presentation describes a drone-assisted urban monitoring concept combining aerial data capture, visual inspection, computer vision, and 3D-scanning ideas to help identify urban visual anomalies.

## Project visuals

### Project poster
![DroneDiscover project poster](docs/dronediscover-poster.jpg)

### Prototype demonstration
![DroneDiscover drone prototype and controller](docs/dronediscover-demo.jpg)

## Available code components

### 1. Image-based waste detection — `camdetect.py`

A Python/OpenCV prototype using HOG features and a Linear SVM classifier to detect garbage in images or video frames.

### 2. Camera stream and object detection — `drone_camera.py`

A Python prototype combining OpenCV, PyTorch/YOLO-based detection, and Flask to expose a camera stream with object-detection functionality.

> These are separate prototype components in the available source files. They should not be interpreted as a fully integrated, production-ready drone system.

## Technologies

- Python
- OpenCV
- HOG feature extraction
- Linear Support Vector Machine (SVM)
- PyTorch / YOLO
- Flask

## Team contribution

This was a five-member collaborative university project. The work was carried out as a team across the project lifecycle. Individual task ownership is not specified here because it has not been independently confirmed.

## Repository contents

- `camdetect.py` — HOG + SVM waste-detection prototype
- `drone_camera.py` — YOLO-based camera detection and Flask streaming prototype
- `requirements.txt` — base Python dependencies
- `docs/` — supporting project documentation and visual assets
- Original project report (PDF)
- Original project presentation (PowerPoint)

## Setup notes

The code depends on external assets and framework files that are not included in this repository, including `models.dat`, the trained YOLO weights, the YOLO `models/` and `utils/` modules, and the Flask HTML templates. Add the compatible assets before attempting to run the prototypes.

This repository is an academic portfolio project and is shared for educational purposes.

## Project documentation

- [Original graduation project report (PDF)](CE%20CP1%20...pdf)
- [Original project presentation (PowerPoint)](%D9%86%D8%B3%D8%AE%D8%A9%20Drone%20Discover-presentation.3.pptx)
