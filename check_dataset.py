"""
check_dataset.py — Dataset validation for Plant Disease Detector
Improvements:
  - All paths match C:\Project\plant_disease_app structure
  - Checks consistency between train/val/test class sets
  - Reports class imbalance ratio (max/min)
  - Corrupt image check uses verify() + re-open (PIL verify() doesn't catch all corruption)
  - No GUI pop-ups — saves sample grid to file instead
"""

import os
from PIL import Image, ImageDraw, ImageFont
from collections import defaultdict
import math

BASE_DIR = r"C:\Project\plant_disease_app\dataset"
SPLITS   = ["train", "val", "test"]

# ==============================
# 1. CLASS DISTRIBUTION
# ==============================
def check_class_distribution():
    print("\n📊 CLASS DISTRIBUTION\n")
    all_counts = {}

    for split in SPLITS:
        split_path = os.path.join(BASE_DIR, split)
        if not os.path.exists(split_path):
            print(f"  ⚠ Missing split folder: {split}")
            continue

        counts = {}
        for cls in sorted(os.listdir(split_path)):
            cls_path = os.path.join(split_path, cls)
            if not os.path.isdir(cls_path):
                continue
            counts[cls] = len(os.listdir(cls_path))

        all_counts[split] = counts
        total = sum(counts.values())
        print(f"  {split.upper()}: {len(counts)} classes, {total} images")

    # Consistency check — same classes in all splits?
    class_sets = {s: set(all_counts[s].keys()) for s in all_counts}
    if len(class_sets) > 1:
        splits_list = list(class_sets.keys())
        ref_set     = class_sets[splits_list[0]]
        for s in splits_list[1:]:
            missing = ref_set - class_sets[s]
            extra   = class_sets[s] - ref_set
            if missing:
                print(f"\n  ⚠ Classes in {splits_list[0]} but missing in {s}: {missing}")
            if extra:
                print(f"\n  ⚠ Classes in {s} but not in {splits_list[0]}: {extra}")

    # Imbalance check on train
    if "train" in all_counts:
        train_counts = all_counts["train"]
        if train_counts:
            max_cls = max(train_counts, key=train_counts.get)
            min_cls = min(train_counts, key=train_counts.get)
            ratio   = train_counts[max_cls] / max(train_counts[min_cls], 1)
            print(f"\n  Train imbalance ratio (max/min): {ratio:.1f}x")
            print(f"    Most:  {max_cls} ({train_counts[max_cls]} images)")
            print(f"    Least: {min_cls} ({train_counts[min_cls]} images)")
            if ratio > 10:
                print("    ⚠ High imbalance — consider WeightedRandomSampler (already used in train_model.py)")

    # Full per-class table for train
    if "train" in all_counts:
        print(f"\n  {'Class':<40} {'Train':>7} {'Val':>7} {'Test':>7}")
        print("  " + "-" * 60)
        all_cls = sorted(all_counts.get("train", {}).keys())
        for cls in all_cls:
            tr = all_counts.get("train", {}).get(cls, 0)
            vl = all_counts.get("val",   {}).get(cls, 0)
            te = all_counts.get("test",  {}).get(cls, 0)
            flag = "  ⚠ low" if min(tr, vl, te) < 5 else ""
            print(f"  {cls:<40} {tr:>7} {vl:>7} {te:>7}{flag}")

# ==============================
# 2. EMPTY FOLDER CHECK
# ==============================
def check_empty_folders():
    print("\n⚠ EMPTY FOLDER CHECK\n")
    found_any = False
    for split in SPLITS:
        split_path = os.path.join(BASE_DIR, split)
        if not os.path.exists(split_path):
            continue
        for cls in os.listdir(split_path):
            cls_path = os.path.join(split_path, cls)
            if os.path.isdir(cls_path) and len(os.listdir(cls_path)) == 0:
                print(f"  ⚠ Empty: {split}/{cls}")
                found_any = True
    if not found_any:
        print("  ✓ No empty folders found.")

# ==============================
# 3. CORRUPT IMAGE CHECK
# ==============================
def check_corrupt_images():
    print("\n🧪 CORRUPT IMAGE CHECK\n")
    corrupt = []
    total   = 0

    for split in SPLITS:
        split_path = os.path.join(BASE_DIR, split)
        if not os.path.exists(split_path):
            continue
        for cls in os.listdir(split_path):
            cls_path = os.path.join(split_path, cls)
            if not os.path.isdir(cls_path):
                continue
            for img_file in os.listdir(cls_path):
                img_path = os.path.join(cls_path, img_file)
                total += 1
                try:
                    img = Image.open(img_path)
                    img.verify()
                    # Re-open needed after verify()
                    img = Image.open(img_path)
                    img.load()
                except Exception as e:
                    corrupt.append((img_path, str(e)))

    if corrupt:
        print(f"  ⚠ Found {len(corrupt)} corrupt images (out of {total}):")
        for path, err in corrupt[:20]:
            print(f"    {path}: {err}")
        if len(corrupt) > 20:
            print(f"    ... and {len(corrupt) - 20} more")
    else:
        print(f"  ✓ All {total} images OK.")

# ==============================
# 4. IMAGE SIZE CHECK
# ==============================
def check_image_sizes():
    print("\n📏 IMAGE SIZE CHECK (sample of 5 per class)\n")
    size_count   = defaultdict(int)
    wrong_size   = []
    EXPECTED     = (224, 224)

    for split in ["train"]:                      # check train only for speed
        split_path = os.path.join(BASE_DIR, split)
        if not os.path.exists(split_path):
            continue
        for cls in os.listdir(split_path):
            cls_path = os.path.join(split_path, cls)
            if not os.path.isdir(cls_path):
                continue
            for i, img_file in enumerate(os.listdir(cls_path)):
                if i >= 5:
                    break
                img_path = os.path.join(cls_path, img_file)
                try:
                    img = Image.open(img_path)
                    size_count[img.size] += 1
                    if img.size != EXPECTED:
                        wrong_size.append((img_path, img.size))
                except:
                    continue

    print("  Size distribution (sample):")
    for size, count in sorted(size_count.items(), key=lambda x: -x[1]):
        marker = " ← expected" if size == EXPECTED else ""
        print(f"    {size}: {count}{marker}")

    if wrong_size:
        print(f"\n  ⚠ {len(wrong_size)} images not {EXPECTED} — transforms will resize them automatically.")
    else:
        print(f"\n  ✓ All sampled images are {EXPECTED}.")

# ==============================
# 5. SAVE SAMPLE GRID (no GUI)
# ==============================
def save_sample_grid(output_path=None):
    if output_path is None:
        output_path = os.path.join(BASE_DIR, "sample_grid.jpg")

    print(f"\n🖼 Saving sample grid to: {output_path}\n")

    split_path = os.path.join(BASE_DIR, "train")
    if not os.path.exists(split_path):
        print("  ⚠ Train folder not found, skipping grid.")
        return

    classes  = sorted(os.listdir(split_path))[:8]   # first 8 classes
    img_size = 112
    cols     = 4
    rows     = math.ceil(len(classes) * 2 / cols)     # 2 imgs per class
    canvas   = Image.new("RGB", (cols * img_size, rows * img_size), color=(30, 30, 30))

    idx = 0
    for cls in classes:
        cls_path = os.path.join(split_path, cls)
        images   = os.listdir(cls_path)[:2]
        for img_file in images:
            try:
                img = Image.open(os.path.join(cls_path, img_file)).convert("RGB")
                img = img.resize((img_size, img_size))
                x   = (idx % cols) * img_size
                y   = (idx // cols) * img_size
                canvas.paste(img, (x, y))
                idx += 1
            except:
                idx += 1
                continue

    canvas.save(output_path)
    print(f"  ✓ Grid saved.")

# ==============================
# MAIN
# ==============================
if __name__ == "__main__":
    check_class_distribution()
    check_empty_folders()
    check_corrupt_images()
    check_image_sizes()
    save_sample_grid()
    print("\n✅ Dataset check complete!")
