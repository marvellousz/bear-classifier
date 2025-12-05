import torch
from torch import nn
from torchvision import transforms, models
from PIL import Image
import gradio as gr

MODEL_PATH = "bear_classifier_resnet18.pt"

# Preprocessing
infer_transform = transforms.Compose([
    transforms.Resize((256, 256)),
    transforms.CenterCrop(224),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406],
                         std=[0.229, 0.224, 0.225]),
])


def load_model():
    checkpoint = torch.load(MODEL_PATH, map_location="cpu")
    class_names = checkpoint["class_names"]

    model = models.resnet18(weights=models.ResNet18_Weights.DEFAULT)
    in_features = model.fc.in_features
    model.fc = nn.Linear(in_features, len(class_names))
    model.load_state_dict(checkpoint["model_state_dict"])
    model.eval()

    return model, class_names


model, class_names = load_model()


def predict(image):
    # image is a numpy array from gradio
    img = Image.fromarray(image).convert("RGB")
    x = infer_transform(img).unsqueeze(0)

    with torch.no_grad():
        outputs = model(x)
        probs = torch.softmax(outputs, dim=1)[0].tolist()

    return {cls: float(p) for cls, p in zip(class_names, probs)}


demo = gr.Interface(
    fn=predict,
    inputs=gr.Image(type="numpy", label="Upload a bear (or teddy) image"),
    outputs=gr.Label(num_top_classes=5),
    title="Bear Classifier 🐻",
    description="Classifies images as black, brown, grizzly, polar, or teddy bear.",
)

if __name__ == "__main__":
    demo.launch()
