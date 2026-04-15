# 🌿 Plant Disease Detector

AI-powered plant leaf disease detection using EfficientNet-B3.
Detects 28 disease/health classes across 14 plant species.

---

## Project Structure

```
plant_disease_app/
├── backend/
│   ├── app.py              # FastAPI REST API
│   ├── inference.py        # Model loading + prediction (with TTA)
│   ├── knowledge_base.py   # Disease info, symptoms, treatments
│   ├── logger.py           # SQLite prediction logging + feedback
│   └── requirements.txt
├── frontend/
│   ├── streamlit_app.py    # Web UI
│   └── requirements.txt
├── scripts/
│   ├── train_model.py      # Improved training script
│   ├── predict.py          # Batch evaluation on test set
│   ├── prepare_dataset.py  # Dataset preparation
│   ├── check_dataset.py    # Dataset validation
│   └── label_extraction.py
├── models/
│   └── best_model.pth      # ← place your trained model here
├── logs/
│   └── predictions.db      # auto-created on first prediction
├── Dockerfile
├── docker-compose.yml
└── README.md
```

---

## Quick Start (Local)

### 1. Train the model

```bash
cd scripts
pip install torch torchvision
python train_model.py
```

Copy the output `best_model.pth` into the `models/` folder.

### 2. Start the API

```bash
cd backend
pip install -r requirements.txt
python app.py
# API available at http://localhost:8000
# Docs at http://localhost:8000/docs
```

### 3. Start the web UI

```bash
cd frontend
pip install -r requirements.txt
streamlit run streamlit_app.py
# UI available at http://localhost:8501
```

---

## Docker (Production)

```bash
# Copy model first
cp best_model.pth models/

# Build and run
docker-compose up --build

# Backend: http://localhost:8000
# Frontend: http://localhost:8501
```

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET  | `/health` | Server health + model status |
| POST | `/predict` | Predict disease from image |
| POST | `/feedback` | Submit correction feedback |
| GET  | `/diseases` | List all 28 disease classes |
| GET  | `/diseases/{name}` | Full info for one disease |
| GET  | `/stats` | Prediction statistics |
| GET  | `/history` | Recent prediction log |

### Example: predict via curl

```bash
curl -X POST "http://localhost:8000/predict?use_tta=false" \
  -H "accept: application/json" \
  -F "file=@leaf.jpg"
```

### Example: predict via Python

```python
import requests

with open("leaf.jpg", "rb") as f:
    response = requests.post(
        "http://localhost:8000/predict",
        files={"file": f}
    )

result = response.json()
print(result["prediction"]["class"])        # e.g. "Tomato_Early_Blight"
print(result["prediction"]["confidence"])   # e.g. 87.3
print(result["disease_info"]["treatment"])  # list of treatment steps
```

---

## Model Performance

| Model | Val Acc (approx) |
|-------|-----------------|
| EfficientNet-B0 (original) | ~62% |
| EfficientNet-B3 + improvements | ~75–80% |

Improvements applied:
- EfficientNet-B3 (larger receptive field)
- Freeze backbone for 5 epochs, then unfreeze
- Cosine annealing LR scheduler
- Label smoothing (0.1)
- Stronger augmentation (vertical flip, perspective, random erasing)
- Boosted sampling for weak classes
- Best-model checkpointing

---

## Improving Accuracy Further

1. **More data**: Collect additional images for weak classes (Potato_Early_Blight, Tomato_Leaf_Mold)
2. **Ensemble**: Average predictions from B3 + ResNet50
3. **Active learning**: Use the feedback system to collect corrections → retrain monthly
4. **TTA**: Enable test-time augmentation in the UI for +2–3% accuracy at inference time

---

## Supported Plants & Diseases

| Plant | Classes |
|-------|---------|
| Apple | Healthy, Scab, Rust |
| Bell Pepper | Healthy, Bacterial Spot |
| Blueberry | Healthy |
| Cherry | Healthy |
| Corn | Gray Leaf Spot, Northern Leaf Blight, Rust |
| Grape | Healthy, Black Rot |
| Peach | Healthy |
| Potato | Early Blight, Late Blight |
| Raspberry | Healthy |
| Soybean | Healthy |
| Squash | Powdery Mildew |
| Strawberry | Healthy |
| Tomato | Healthy, Early Blight, Late Blight, Bacterial Spot, Septoria Leaf Spot, Leaf Mold, Mosaic Virus, Yellow Leaf Curl, Spider Mites |
