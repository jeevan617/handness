from flask import Flask, render_template, request
import torch
from PIL import Image
from train import MultiTaskResNet, HandwritingDataset, DATASET_DIR

app = Flask(__name__)

# Load dataset just to get encoders
dataset = HandwritingDataset(DATASET_DIR)
gender_classes = dataset.gender_encoder.classes_
hand_classes = dataset.hand_encoder.classes_
age_classes = dataset.age_encoder.classes_

# Load trained model
device = "mps" if torch.backends.mps.is_available() else "cpu"
model = MultiTaskResNet(
    num_gender=len(gender_classes),
    num_hand=len(hand_classes),
    num_age=len(age_classes)
).to(device)

model.load_state_dict(torch.load("handwriting.pth", map_location=device))
model.eval()
transform = dataset.transform

# Routes
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict():
    file = request.files["file"]
    img = Image.open(file).convert("RGB")
    img = transform(img).unsqueeze(0).to(device)

    with torch.no_grad():
        pred_g, pred_h, pred_a = model(img)

    result = {
        "gender": gender_classes[pred_g.argmax(1).item()],
        "hand": hand_classes[pred_h.argmax(1).item()],
        "age": age_classes[pred_a.argmax(1).item()]
    }

    return render_template("index.html", result=result)


if __name__ == "__main__":
    app.run(port=5001, debug=True)