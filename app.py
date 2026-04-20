from flask import Flask, render_template, request
from ultralytics import YOLO
import os

app = Flask(__name__)

# Load your trained model
model = YOLO("runs/detect/train-3/weights/best.pt")

# Upload folder
UPLOAD_FOLDER = "static"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    file = request.files["image"]

    if file:
        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)

        # Run detection
        results = model(filepath)

        # Save output image with bounding boxes
        results[0].save(filename=filepath)

        return render_template("index.html", image=filepath)

    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)