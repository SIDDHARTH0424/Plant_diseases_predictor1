import torch
import torch.nn as nn
from torchvision import transforms
from torchvision.models import efficientnet_b3, EfficientNet_B3_Weights
from PIL import Image
import os


DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# Standard inference transform
INFER_TRANSFORM = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
])

# TTA transforms — 5 augmented versions of the same image
TTA_TRANSFORMS = [
    transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
    ]),
    transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.RandomHorizontalFlip(p=1.0),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
    ]),
    transforms.Compose([
        transforms.Resize((256, 256)),
        transforms.CenterCrop(224),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
    ]),
    transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.RandomRotation(degrees=(90, 90)),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
    ]),
    transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ColorJitter(brightness=0.1, contrast=0.1),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
    ]),
]


def load_model(model_path: str):
    """Load model and class list from checkpoint."""
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model not found at {model_path}")

    checkpoint = torch.load(model_path, map_location=DEVICE)

    # Support both formats: dict checkpoint or raw state_dict
    if isinstance(checkpoint, dict) and "state_dict" in checkpoint:
        state_dict = checkpoint["state_dict"]
        classes = checkpoint["classes"]
    else:
        # Legacy format: raw state_dict, derive classes from keys
        state_dict = checkpoint
        num_classes = state_dict["classifier.1.weight"].shape[0]
        classes = [str(i) for i in range(num_classes)]
        print("Warning: model saved without class names. Using index labels.")

    model = efficientnet_b3(weights=None)
    model.classifier[1] = nn.Linear(model.classifier[1].in_features, len(classes))
    model.load_state_dict(state_dict)
    model = model.to(DEVICE)
    model.eval()

    return model, classes


def predict_image(image_path: str, model, classes, top_k: int = 5):
    """Single-pass prediction."""
    img = Image.open(image_path).convert("RGB")
    tensor = INFER_TRANSFORM(img).unsqueeze(0).to(DEVICE)

    with torch.no_grad():
        outputs = model(tensor)
        probs = torch.softmax(outputs, dim=1)[0]

    top = torch.topk(probs, min(top_k, len(classes)))
    return [
        {
            "class": classes[i.item()],
            "confidence": round(probs[i.item()].item() * 100, 2)
        }
        for i in top.indices
    ]


def predict_image_tta(image_path: str, model, classes, top_k: int = 5):
    """Test-time augmentation: average predictions over 5 transforms."""
    img = Image.open(image_path).convert("RGB")
    all_probs = torch.zeros(len(classes)).to(DEVICE)

    with torch.no_grad():
        for transform in TTA_TRANSFORMS:
            tensor = transform(img).unsqueeze(0).to(DEVICE)
            outputs = model(tensor)
            probs = torch.softmax(outputs, dim=1)[0]
            all_probs += probs

    all_probs /= len(TTA_TRANSFORMS)

    top = torch.topk(all_probs, min(top_k, len(classes)))
    return [
        {
            "class": classes[i.item()],
            "confidence": round(all_probs[i.item()].item() * 100, 2)
        }
        for i in top.indices
    ]
