from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
import uvicorn
import tempfile
import os
import hashlib
import datetime

from inference import load_model, predict_image, predict_image_tta
from knowledge_base import get_disease_info, get_all_diseases
from logger import log_prediction, get_recent_logs, submit_feedback, get_stats

app = FastAPI(
    title="Plant Disease Detector API",
    description="AI-powered plant leaf disease detection",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load model once at startup
print("Loading model...")
model, classes = load_model(os.path.join(os.path.dirname(__file__), "..", "models", "best_model.pth"))
print(f"Model loaded. {len(classes)} classes.")


def interpret_confidence(results):
    top = results[0]
    confidence = top["confidence"]
    if confidence < 40:
        return "uncertain"
    elif confidence < 65:
        return "low"
    elif confidence < 85:
        return "medium"
    else:
        return "high"


@app.get("/health")
def health():
    return {
        "status": "ok",
        "model_loaded": model is not None,
        "classes": len(classes),
        "timestamp": datetime.datetime.now().isoformat()
    }


@app.post("/predict")
async def predict(file: UploadFile = File(...), use_tta: bool = False):
    if not file.content_type.startswith("image/"):
        raise HTTPException(status_code=400, detail="File must be an image")

    contents = await file.read()

    # hash for logging / deduplication
    image_hash = hashlib.md5(contents).hexdigest()

    with tempfile.NamedTemporaryFile(delete=False, suffix=".jpg") as tmp:
        tmp.write(contents)
        tmp_path = tmp.name

    try:
        if use_tta:
            results = predict_image_tta(tmp_path, model, classes)
        else:
            results = predict_image(tmp_path, model, classes)
    finally:
        os.unlink(tmp_path)

    confidence_level = interpret_confidence(results)
    top_class = results[0]["class"]

    # Get disease knowledge
    disease_info = get_disease_info(top_class)

    # Log prediction
    log_prediction(image_hash, top_class, results[0]["confidence"])

    # Build response
    response = {
        "prediction": {
            "class": top_class,
            "confidence": results[0]["confidence"],
            "confidence_level": confidence_level,
            "alternatives": results[1:3]
        },
        "disease_info": disease_info,
        "image_hash": image_hash,
        "method": "tta" if use_tta else "standard"
    }

    if confidence_level == "uncertain":
        response["warning"] = "Confidence too low. Try a clearer, closer image of the leaf."

    return response


@app.post("/feedback")
async def feedback(image_hash: str, correct: bool, correct_class: str = None):
    submit_feedback(image_hash, correct, correct_class)
    return {"status": "feedback recorded"}


@app.get("/diseases")
def list_diseases():
    return get_all_diseases()


@app.get("/diseases/{class_name}")
def get_disease(class_name: str):
    info = get_disease_info(class_name)
    if not info:
        raise HTTPException(status_code=404, detail="Disease not found")
    return info


@app.get("/stats")
def stats():
    return get_stats()


@app.get("/history")
def history(limit: int = 20):
    return get_recent_logs(limit)


if __name__ == "__main__":
    uvicorn.run("app:app", host="0.0.0.0", port=8000, reload=True)
