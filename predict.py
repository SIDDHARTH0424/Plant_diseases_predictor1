"""
predict.py — Batch evaluation script for Plant Disease Detector
Now includes:
✔ Confusion Matrix (normal + normalized)
✔ CSV export
✔ Robust checkpoint loading
"""

import os
import torch
import torch.nn as nn
from torchvision import transforms, datasets
from torchvision.models import efficientnet_b3
from torch.utils.data import DataLoader
from collections import defaultdict
import csv

# NEW IMPORTS
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix
import numpy as np

# ==============================
# CONFIG
# ==============================
MODEL_PATH = r"C:\Project\plant_disease_app\models\best_model.pth"
TEST_DIR   = r"C:\Project\plant_disease_app\dataset\test"
RESULTS_CSV= r"C:\Project\plant_disease_app\dataset\test_results.csv"

BATCH_SIZE = 16
DEVICE     = torch.device("cuda" if torch.cuda.is_available() else "cpu")
print(f"Device: {DEVICE}")


# ==============================
# MAIN FUNCTION (IMPORTANT FIX)
# ==============================
def main():

    # ==============================
    # LOAD MODEL
    # ==============================
    checkpoint = torch.load(MODEL_PATH, map_location=DEVICE)

    if isinstance(checkpoint, dict) and "state_dict" in checkpoint:
        state_dict  = checkpoint["state_dict"]
        class_names = checkpoint["classes"]
        print(f"✓ Loaded checkpoint with {len(class_names)} class names")
    else:
        state_dict  = checkpoint
        class_names = sorted(os.listdir(TEST_DIR))
        print(f"⚠ Legacy checkpoint: using test folder ({len(class_names)} classes)")

    NUM_CLASSES = len(class_names)

    model = efficientnet_b3(weights=None)
    model.classifier[1] = nn.Linear(model.classifier[1].in_features, NUM_CLASSES)
    model.load_state_dict(state_dict)
    model = model.to(DEVICE)
    model.eval()

    # ==============================
    # DATASET
    # ==============================
    transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize([0.485, 0.456, 0.406],
                             [0.229, 0.224, 0.225])
    ])

    test_dataset = datasets.ImageFolder(TEST_DIR, transform=transform)
    test_loader  = DataLoader(
        test_dataset,
        batch_size=BATCH_SIZE,
        shuffle=False,
        num_workers=2   # keep >0 now safe due to main guard
    )

    if test_dataset.classes != class_names:
        print("⚠ Class order mismatch between dataset and checkpoint")

    # ==============================
    # EVALUATION
    # ==============================
    correct = 0
    total   = 0
    class_correct = defaultdict(int)
    class_total   = defaultdict(int)

    # NEW: store predictions
    all_labels = []
    all_preds  = []

    with torch.no_grad():
        for images, labels in test_loader:
            images, labels = images.to(DEVICE), labels.to(DEVICE)

            outputs   = model(images)
            predicted = outputs.argmax(1)

            # store for confusion matrix
            all_labels.extend(labels.cpu().numpy())
            all_preds.extend(predicted.cpu().numpy())

            correct += (predicted == labels).sum().item()
            total   += labels.size(0)

            for label, pred in zip(labels, predicted):
                cls = test_dataset.classes[label.item()]
                class_total[cls] += 1
                if pred.item() == label.item():
                    class_correct[cls] += 1

    # ==============================
    # RESULTS
    # ==============================
    overall_acc = 100 * correct / total
    print(f"\n🌿 TEST RESULTS")
    print(f"Overall Accuracy: {overall_acc:.2f}%  ({correct}/{total})\n")

    rows = []
    print(f"{'Class':<40} {'Acc':>7}  {'Correct':>8}  {'Total':>7}")
    print("-" * 68)

    for cls in sorted(class_total):
        acc = 100 * class_correct[cls] / class_total[cls] if class_total[cls] else 0.0
        rows.append({
            "class": cls,
            "accuracy": round(acc, 2),
            "correct": class_correct[cls],
            "total": class_total[cls]
        })

        flag = "  ⚠" if acc < 50 else ""
        print(f"{cls:<40} {acc:>6.2f}%  {class_correct[cls]:>8}  {class_total[cls]:>7}{flag}")

    # Worst classes
    print("\n📉 Worst 5 classes:")
    worst = sorted(rows, key=lambda x: x["accuracy"])[:5]
    for r in worst:
        print(f"  {r['class']}: {r['accuracy']:.2f}%")

    # Save CSV
    with open(RESULTS_CSV, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=["class", "accuracy", "correct", "total"])
        writer.writeheader()
        writer.writerows(rows)

    print(f"\n✅ Per-class results saved to: {RESULTS_CSV}")

    # ==============================
    # CONFUSION MATRIX
    # ==============================
    cm = confusion_matrix(all_labels, all_preds)

    # NORMAL
    plt.figure(figsize=(14, 12))
    sns.heatmap(cm, cmap="Blues",
                xticklabels=class_names,
                yticklabels=class_names)
    plt.title("Confusion Matrix")
    plt.xlabel("Predicted")
    plt.ylabel("Actual")
    plt.xticks(rotation=90)
    plt.tight_layout()
    plt.savefig("confusion_matrix.png", dpi=300)
    plt.show()

    # NORMALIZED
    cm_norm = cm.astype('float') / cm.sum(axis=1)[:, np.newaxis]

    plt.figure(figsize=(14, 12))
    sns.heatmap(cm_norm, cmap="Blues",
                xticklabels=class_names,
                yticklabels=class_names)
    plt.title("Normalized Confusion Matrix")
    plt.xlabel("Predicted")
    plt.ylabel("Actual")
    plt.xticks(rotation=90)
    plt.tight_layout()
    plt.savefig("confusion_matrix_normalized.png", dpi=300)
    plt.show()


# ==============================
# ENTRY POINT (CRITICAL FIX)
# ==============================
if __name__ == "__main__":
    import multiprocessing
    multiprocessing.freeze_support()
    main()