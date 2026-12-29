from flask import Flask, render_template, Response, request
import cv2
import torch

from models.common import DetectMultiBackend
from utils.dataloaders import LoadImages
from utils.general import Profile, check_img_size, non_max_suppression, scale_boxes
from utils.plots import Annotator, colors
from utils.torch_utils import select_device

app = Flask(__name__, template_folder="./templates")
ROOT = app.root_path
WEIGHTS = ROOT + "/static/final_model.pt"
DATA = ROOT + "/static/data/coco128.yaml"
IMAGE_SIZE = (640, 640)
CONFIDENCE_THRESHOLD = 0.25
IOU_THRESHOLD = 0.45
MAX_DETECTIONS = 1000

device = select_device("")
model = DetectMultiBackend(WEIGHTS, device=device, data=DATA, fp16=False)
stride, names, is_pytorch = model.stride, model.names, model.pt
IMAGE_SIZE = check_img_size(IMAGE_SIZE, s=stride)
camera = None


def detect_image(image_path):
    dataset = LoadImages(image_path, img_size=IMAGE_SIZE, stride=stride, auto=is_pytorch)
    model.warmup(imgsz=(1, 3, *IMAGE_SIZE))
    profiles = (Profile(), Profile(), Profile())

    for _, image, original_image, _, _ in dataset:
        with profiles[0]:
            tensor = torch.from_numpy(image).to(model.device)
            tensor = tensor.half() if model.fp16 else tensor.float()
            tensor /= 255
            if tensor.ndim == 3:
                tensor = tensor[None]

        with profiles[1]:
            predictions = model(tensor, augment=False, visualize=False)

        with profiles[2]:
            predictions = non_max_suppression(
                predictions, CONFIDENCE_THRESHOLD, IOU_THRESHOLD,
                max_det=MAX_DETECTIONS
            )

        for detections in predictions:
            output = original_image.copy()
            annotator = Annotator(output, line_width=2, example=str(names))
            if len(detections):
                detections[:, :4] = scale_boxes(
                    tensor.shape[2:], detections[:, :4], output.shape
                ).round()
                for *box, confidence, class_id in reversed(detections):
                    class_id = int(class_id)
                    annotator.box_label(
                        box, f"{names[class_id]} {confidence:.2f}",
                        color=colors(class_id, True)
                    )
            return annotator.result()
    return None


def generate_frames():
    global camera
    while camera is not None and camera.isOpened():
        success, frame = camera.read()
        if not success:
            break
        frame = cv2.flip(frame, 1)
        frame_path = ROOT + "/static/frame.jpg"
        cv2.imwrite(frame_path, frame)
        result = detect_image(frame_path)
        if result is None:
            result = frame
        encoded, buffer = cv2.imencode(".jpg", result)
        if encoded:
            yield (b"--frame\r\nContent-Type: image/jpeg\r\n\r\n"
                   + buffer.tobytes() + b"\r\n")


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/video_feed")
def video_feed():
    return Response(generate_frames(),
                    mimetype="multipart/x-mixed-replace; boundary=frame")


@app.route("/requests", methods=["GET", "POST"])
def camera_controls():
    global camera
    if request.method == "POST" and request.form.get("stop") == "Stop/Start":
        if camera is not None and camera.isOpened():
            camera.release()
            camera = None
        else:
            camera = cv2.VideoCapture(0)
    return render_template("index.html")


if __name__ == "__main__":
    camera = cv2.VideoCapture(0)
    try:
        app.run(host="127.0.0.1", port=5000, debug=False)
    finally:
        if camera is not None:
            camera.release()
        cv2.destroyAllWindows()
