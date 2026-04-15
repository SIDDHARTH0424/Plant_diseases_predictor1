"""
train_model.py — Improved training script for Plant Disease Detector
Improvements:
  - Saves checkpoint with class names (compatible with backend inference.py)
  - Uses EfficientNet-B3 (matches backend inference.py)
  - Cosine annealing LR scheduler
  - Label smoothing loss
  - Freeze backbone for first N epochs, then unfreeze
  - Best-model checkpointing (saves best val acc, not just last epoch)
  - Richer per-epoch logging
  - Fixed: Windows multiprocessing guard (if __name__ == '__main__')
  - Fixed: Double forward pass bug in training loop
"""

import os
import torch
import torch.nn as nn
from torch.utils.data import DataLoader, WeightedRandomSampler
from torchvision import datasets, transforms
from torchvision.models import efficientnet_b3, EfficientNet_B3_Weights
from collections import Counter

# ==============================
# CONFIG — edit these paths
# ==============================
BASE_DIR    = r"C:\Project\plant_disease_app\dataset"
TRAIN_DIR   = os.path.join(BASE_DIR, "train")
VAL_DIR     = os.path.join(BASE_DIR, "val")
OUTPUT_PATH = r"C:\Project\plant_disease_app\models\best_model.pth"

BATCH_SIZE      = 16
EPOCHS          = 20
LR              = 3e-4
FREEZE_EPOCHS   = 5
LABEL_SMOOTHING = 0.1

# ==============================
# TRANSFORMS
# ==============================
train_transforms = transforms.Compose([
    transforms.Resize((256, 256)),
    transforms.RandomCrop(224),
    transforms.RandomHorizontalFlip(),
    transforms.RandomVerticalFlip(),
    transforms.RandomRotation(20),
    transforms.ColorJitter(brightness=0.3, contrast=0.3, saturation=0.2),
    transforms.RandomPerspective(distortion_scale=0.2, p=0.3),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225]),
    transforms.RandomErasing(p=0.2),
])

val_transforms = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
])


def main():
    DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Using device: {DEVICE}")

    # ==============================
    # DATASETS
    # ==============================
    train_dataset = datasets.ImageFolder(TRAIN_DIR, transform=train_transforms)
    val_dataset   = datasets.ImageFolder(VAL_DIR,   transform=val_transforms)
    CLASS_NAMES   = train_dataset.classes
    NUM_CLASSES   = len(CLASS_NAMES)
    print(f"Classes: {NUM_CLASSES} | Train: {len(train_dataset)} | Val: {len(val_dataset)}")

    # Weighted sampler to handle class imbalance
    class_counts = Counter(train_dataset.targets)
    weights      = torch.DoubleTensor([1.0 / class_counts[t] for t in train_dataset.targets])
    sampler      = WeightedRandomSampler(weights, len(weights), replacement=True)

    train_loader = DataLoader(train_dataset, batch_size=BATCH_SIZE, sampler=sampler,
                              num_workers=2, pin_memory=True)
    val_loader   = DataLoader(val_dataset,   batch_size=BATCH_SIZE, shuffle=False,
                              num_workers=2, pin_memory=True)

    # ==============================
    # MODEL — EfficientNet-B3
    # ==============================
    model = efficientnet_b3(weights=EfficientNet_B3_Weights.DEFAULT)
    model.classifier[1] = nn.Linear(model.classifier[1].in_features, NUM_CLASSES)

    # Freeze backbone
    for name, param in model.named_parameters():
        if "classifier" not in name:
            param.requires_grad = False

    model = model.to(DEVICE)

    # ==============================
    # LOSS + OPTIMIZER + SCHEDULER
    # ==============================
    criterion = nn.CrossEntropyLoss(label_smoothing=LABEL_SMOOTHING)
    optimizer = torch.optim.AdamW(
        filter(lambda p: p.requires_grad, model.parameters()), lr=LR, weight_decay=1e-4
    )
    scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=EPOCHS)

    # ==============================
    # TRAINING LOOP
    # ==============================
    best_val_acc = 0.0

    for epoch in range(1, EPOCHS + 1):

        # Unfreeze backbone after FREEZE_EPOCHS
        if epoch == FREEZE_EPOCHS + 1:
            print("\n>>> Unfreezing backbone for fine-tuning <<<\n")
            for param in model.parameters():
                param.requires_grad = True
            optimizer = torch.optim.AdamW(
                model.parameters(), lr=LR / 10, weight_decay=1e-4
            )
            scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(
                optimizer, T_max=EPOCHS - FREEZE_EPOCHS
            )

        # --- Train ---
        model.train()
        train_loss, correct, total = 0.0, 0, 0

        for images, labels in train_loader:
            images, labels = images.to(DEVICE), labels.to(DEVICE)
            optimizer.zero_grad()
            outputs = model(images)          # single forward pass
            loss    = criterion(outputs, labels)
            loss.backward()
            optimizer.step()

            train_loss += loss.item()
            correct    += (outputs.argmax(1) == labels).sum().item()
            total      += labels.size(0)

        scheduler.step()
        train_acc = 100 * correct / total

        # --- Validate ---
        model.eval()
        val_loss, correct, total = 0.0, 0, 0

        with torch.no_grad():
            for images, labels in val_loader:
                images, labels = images.to(DEVICE), labels.to(DEVICE)
                outputs = model(images)
                val_loss += criterion(outputs, labels).item()
                correct  += (outputs.argmax(1) == labels).sum().item()
                total    += labels.size(0)

        val_acc = 100 * correct / total
        lr_now  = optimizer.param_groups[0]["lr"]

        print(f"Epoch {epoch:02d}/{EPOCHS} | LR: {lr_now:.2e} | "
              f"Train Loss: {train_loss:.3f} Acc: {train_acc:.2f}% | "
              f"Val Loss: {val_loss:.3f} Acc: {val_acc:.2f}%", end="")

        if val_acc > best_val_acc:
            best_val_acc = val_acc
            os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
            torch.save({"state_dict": model.state_dict(), "classes": CLASS_NAMES}, OUTPUT_PATH)
            print("  ✅ saved")
        else:
            print()

    print(f"\n✅ Training complete. Best Val Acc: {best_val_acc:.2f}%")
    print(f"   Model saved to: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()