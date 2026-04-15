"""
label_extraction.py — Extract & compare folder labels from both datasets
Improvements:
  - Scans both PlantDoc AND PlantVillage
  - Shows which folders are already in label_map.json vs unmapped
  - Suggests label_map.json additions for unmapped folders
"""

import os
import json

BASE_DIR         = r"C:\Project\plant_disease_app"
PLANTDOC_DIR     = os.path.join(BASE_DIR, "PlantDoc Classification dataset")
PLANTVILLAGE_DIR = os.path.join(BASE_DIR, "PlantVillage Dataset", "plantvillage dataset", "color")
LABEL_MAP_FILE   = os.path.join(BASE_DIR, "scripts", "label_map.json")

def get_folders(path):
    if not os.path.exists(path):
        print(f"  ⚠ Not found: {path}")
        return set()
    return {d for d in os.listdir(path) if os.path.isdir(os.path.join(path, d))}


if __name__ == "__main__":
    # Load existing label map
    with open(LABEL_MAP_FILE) as f:
        label_map = json.load(f)

    mapped_sources = set(label_map.keys())

    # Collect folder names
    plantdoc_train = get_folders(os.path.join(PLANTDOC_DIR, "train"))
    plantdoc_test  = get_folders(os.path.join(PLANTDOC_DIR, "test"))
    plantvillage   = get_folders(PLANTVILLAGE_DIR)

    all_sources    = plantdoc_train | plantdoc_test | plantvillage

    # Mapped vs unmapped
    mapped         = all_sources & mapped_sources
    unmapped       = all_sources - mapped_sources

    print(f"\n📁 PlantDoc train:    {len(plantdoc_train)} folders")
    print(f"📁 PlantDoc test:     {len(plantdoc_test)} folders")
    print(f"📁 PlantVillage:      {len(plantvillage)} folders")
    print(f"\nTotal unique folders: {len(all_sources)}")
    print(f"Already in label_map: {len(mapped)}")
    print(f"Unmapped (need adding): {len(unmapped)}")

    if unmapped:
        print("\n⚠ UNMAPPED FOLDERS — add these to label_map.json:\n")
        suggestions = {}
        for folder in sorted(unmapped):
            # Guess a unified name: strip dataset-specific prefixes/suffixes
            guess = folder.replace("___", "_").replace(",_", "_").replace(" ", "_")
            suggestions[folder] = guess
            print(f'  "{folder}": "{guess}",')

        # Optionally write suggestions to a file for review
        suggestion_path = os.path.join(BASE_DIR, "scripts", "label_map_suggestions.json")
        with open(suggestion_path, "w") as f:
            json.dump(suggestions, f, indent=4)
        print(f"\n  Suggestions saved to: {suggestion_path}")
        print("  Review and merge into label_map.json manually.")
    else:
        print("\n✅ All folders are already mapped in label_map.json.")

    # Show all mapped targets (unified class names)
    print(f"\n📋 Unified classes in label_map.json ({len(set(label_map.values()))}):")
    for cls in sorted(set(label_map.values())):
        print(f"  - {cls}")
