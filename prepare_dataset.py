"""
prepare_dataset.py — Dataset preparation for Plant Disease Detector
Paths updated to match C:\Project\plant_disease_app project structure.
Improvements:
  - Deduplicates files across PlantVillage + PlantDoc using MD5 hashing
  - Skips already-processed files (resumable)
  - Logs skipped/unmapped folders clearly
  - Prints per-class image count summary after split
"""

import os
import shutil
import random
import json
import hashlib
from PIL import Image
import pandas as pd
from collections import defaultdict

# ==============================
# CONFIG
# ==============================
BASE_DIR          = r"C:\Project\plant_disease_app"

PLANTDOC_DIR      = os.path.join(BASE_DIR, "PlantDoc Classification dataset")
PLANTVILLAGE_DIR  = os.path.join(BASE_DIR, "PlantVillage Dataset", "plantvillage dataset", "color")

OUTPUT_DIR        = os.path.join(BASE_DIR, "dataset")
PROCESSED_DIR     = os.path.join(OUTPUT_DIR, "processed")
NORMALIZED_DIR    = os.path.join(OUTPUT_DIR, "normalized")
TRAIN_DIR         = os.path.join(OUTPUT_DIR, "train")
VAL_DIR           = os.path.join(OUTPUT_DIR, "val")
TEST_DIR          = os.path.join(OUTPUT_DIR, "test")

LABEL_MAP_FILE    = os.path.join(BASE_DIR, "label_map.json")

IMG_SIZE          = (224, 224)
SPLIT_RATIO       = (0.70, 0.15, 0.15)
RANDOM_SEED       = 42

random.seed(RANDOM_SEED)

# ==============================
# HELPERS
# ==============================
def md5(path):
    h = hashlib.md5()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def process_images(input_dir, output_dir, source_name):
    """Resize all images into output_dir/<label>/, deduplicating by MD5."""
    print(f"\n[1] Processing {source_name} from:\n    {input_dir}")
    seen_hashes = set()
    copied = skipped_fmt = skipped_dup = 0

    for root, _, files in os.walk(input_dir):
        label    = os.path.basename(root)
        save_dir = os.path.join(output_dir, label)

        for file in files:
            if not file.lower().endswith((".jpg", ".jpeg", ".png")):
                continue

            src = os.path.join(root, file)
            try:
                h = md5(src)
                if h in seen_hashes:
                    skipped_dup += 1
                    continue
                seen_hashes.add(h)

                os.makedirs(save_dir, exist_ok=True)
                dst = os.path.join(save_dir, f"{h}.jpg")

                if os.path.exists(dst):          # resumable
                    continue

                img = Image.open(src).convert("RGB").resize(IMG_SIZE)
                img.save(dst, quality=95)
                copied += 1

            except Exception as e:
                print(f"   ⚠ Skipping {src}: {e}")
                skipped_fmt += 1

    print(f"   ✓ Copied: {copied} | Duplicates skipped: {skipped_dup} | Format errors: {skipped_fmt}")


def normalize_labels(input_dir, output_dir, label_map):
    """Remap folder names using label_map.json into unified class names."""
    print("\n[2] Normalizing labels...")
    unmapped = []

    for folder in sorted(os.listdir(input_dir)):
        folder_path = os.path.join(input_dir, folder)
        if not os.path.isdir(folder_path):
            continue

        if folder not in label_map:
            unmapped.append(folder)
            continue

        new_label = label_map[folder]
        new_path  = os.path.join(output_dir, new_label)
        os.makedirs(new_path, exist_ok=True)

        for file in os.listdir(folder_path):
            src = os.path.join(folder_path, file)
            dst = os.path.join(new_path, file)
            if not os.path.exists(dst):
                shutil.copy(src, dst)

    if unmapped:
        print(f"   ⚠ Unmapped folders ({len(unmapped)}) — add to label_map.json if needed:")
        for u in unmapped:
            print(f"     - {u}")
    else:
        print("   ✓ All folders mapped successfully.")


def split_data(source_dir):
    """Split normalized data into train/val/test."""
    print("\n[3] Splitting dataset...")
    counts = defaultdict(lambda: {"train": 0, "val": 0, "test": 0})

    for cls in sorted(os.listdir(source_dir)):
        cls_path = os.path.join(source_dir, cls)
        if not os.path.isdir(cls_path):
            continue

        images = os.listdir(cls_path)
        random.shuffle(images)
        n = len(images)
        t = int(SPLIT_RATIO[0] * n)
        v = int(SPLIT_RATIO[1] * n)

        splits = {
            TRAIN_DIR: images[:t],
            VAL_DIR:   images[t:t+v],
            TEST_DIR:  images[t+v:]
        }

        for split_dir, img_list in splits.items():
            split_name    = os.path.basename(split_dir)
            split_cls_dir = os.path.join(split_dir, cls)
            os.makedirs(split_cls_dir, exist_ok=True)

            for img in img_list:
                src = os.path.join(cls_path, img)
                dst = os.path.join(split_cls_dir, img)
                if not os.path.exists(dst):
                    shutil.copy(src, dst)
                counts[cls][split_name] += 1

    # Summary table
    print(f"\n   {'Class':<35} {'Train':>7} {'Val':>7} {'Test':>7} {'Total':>7}")
    print("   " + "-" * 62)
    for cls in sorted(counts):
        tr = counts[cls]["train"]
        vl = counts[cls]["val"]
        te = counts[cls]["test"]
        print(f"   {cls:<35} {tr:>7} {vl:>7} {te:>7} {tr+vl+te:>7}")


def create_metadata():
    """Write a metadata CSV for all splits."""
    print("\n[4] Creating metadata.csv...")
    data = []
    for split in ["train", "val", "test"]:
        split_path = os.path.join(OUTPUT_DIR, split)
        if not os.path.exists(split_path):
            continue
        for cls in os.listdir(split_path):
            cls_path = os.path.join(split_path, cls)
            if not os.path.isdir(cls_path):
                continue
            for img in os.listdir(cls_path):
                data.append([os.path.join(cls_path, img), cls, split])

    df = pd.DataFrame(data, columns=["image_path", "label", "split"])
    csv_path = os.path.join(OUTPUT_DIR, "metadata.csv")
    df.to_csv(csv_path, index=False)
    print(f"   ✓ Saved: {csv_path} ({len(df)} rows)")

# ==============================
# MAIN
# ==============================
if __name__ == "__main__":
    with open(LABEL_MAP_FILE) as f:
        label_map = json.load(f)

    # PlantVillage color images
    process_images(PLANTVILLAGE_DIR, PROCESSED_DIR, "PlantVillage (color)")

    # PlantDoc train + test
    process_images(os.path.join(PLANTDOC_DIR, "train"), PROCESSED_DIR, "PlantDoc train")
    process_images(os.path.join(PLANTDOC_DIR, "test"),  PROCESSED_DIR, "PlantDoc test")

    normalize_labels(PROCESSED_DIR, NORMALIZED_DIR, label_map)
    split_data(NORMALIZED_DIR)
    create_metadata()

    print("\n✅ Dataset ready for training!")
