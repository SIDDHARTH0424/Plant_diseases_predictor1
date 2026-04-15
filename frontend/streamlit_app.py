"""
streamlit_app.py — Plant Disease Detector Web UI
Run: streamlit run streamlit_app.py
"""

import streamlit as st
import requests
from PIL import Image
import io
import json

# ==============================
# CONFIG
# ==============================
API_URL = "http://localhost:8000"

SEVERITY_COLOR = {
    "none":     "#22c55e",
    "medium":   "#f59e0b",
    "high":     "#ef4444",
    "critical": "#dc2626",
}

SEVERITY_LABEL = {
    "none":     "✅ Healthy",
    "medium":   "⚠️ Moderate",
    "high":     "🔴 Severe",
    "critical": "🚨 Critical",
}

CONFIDENCE_COLOR = {
    "high":      "#22c55e",
    "medium":    "#f59e0b",
    "low":       "#ef4444",
    "uncertain": "#9ca3af",
}

# ==============================
# PAGE CONFIG
# ==============================
st.set_page_config(
    page_title="Plant Disease Detector",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==============================
# CUSTOM CSS
# ==============================
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600&family=DM+Serif+Display&display=swap');

    html, body, [class*="css"] {
        font-family: 'DM Sans', sans-serif;
    }

    .main-title {
        font-family: 'DM Serif Display', serif;
        font-size: 2.8rem;
        color: #14532d;
        margin-bottom: 0;
    }

    .subtitle {
        color: #6b7280;
        font-size: 1.05rem;
        margin-top: 0.2rem;
        margin-bottom: 2rem;
    }

    .result-card {
        background: #f0fdf4;
        border: 1px solid #bbf7d0;
        border-radius: 12px;
        padding: 1.5rem;
        margin-top: 1rem;
    }

    .disease-name {
        font-family: 'DM Serif Display', serif;
        font-size: 1.8rem;
        color: #14532d;
    }

    .confidence-bar-bg {
        background: #e5e7eb;
        border-radius: 4px;
        height: 8px;
        margin-top: 4px;
    }

    .info-section {
        background: white;
        border: 1px solid #e5e7eb;
        border-radius: 10px;
        padding: 1.2rem;
        margin-top: 1rem;
    }

    .section-header {
        font-weight: 600;
        font-size: 0.85rem;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: #6b7280;
        margin-bottom: 0.6rem;
    }

    .treatment-item {
        background: #f0fdf4;
        border-left: 3px solid #22c55e;
        padding: 0.4rem 0.8rem;
        margin-bottom: 0.4rem;
        border-radius: 0 6px 6px 0;
        font-size: 0.9rem;
    }

    .symptom-item {
        background: #fff7ed;
        border-left: 3px solid #f59e0b;
        padding: 0.4rem 0.8rem;
        margin-bottom: 0.4rem;
        border-radius: 0 6px 6px 0;
        font-size: 0.9rem;
    }

    .prevention-item {
        background: #eff6ff;
        border-left: 3px solid #3b82f6;
        padding: 0.4rem 0.8rem;
        margin-bottom: 0.4rem;
        border-radius: 0 6px 6px 0;
        font-size: 0.9rem;
    }

    .stButton > button {
        background-color: #16a34a;
        color: white;
        border: none;
        border-radius: 8px;
        font-family: 'DM Sans', sans-serif;
        font-weight: 500;
    }

    .stButton > button:hover {
        background-color: #15803d;
    }

    .metric-box {
        background: white;
        border: 1px solid #e5e7eb;
        border-radius: 10px;
        padding: 1rem;
        text-align: center;
    }

    .warning-box {
        background: #fff7ed;
        border: 1px solid #fed7aa;
        border-radius: 10px;
        padding: 1rem;
        color: #92400e;
    }
</style>
""", unsafe_allow_html=True)


# ==============================
# SIDEBAR
# ==============================
with st.sidebar:
    st.markdown("### ⚙️ Settings")

    use_tta = st.toggle(
        "Test-Time Augmentation",
        value=False,
        help="Runs 5 augmented versions of the image and averages predictions. Slower but more accurate."
    )

    st.markdown("---")
    st.markdown("### 📊 System Stats")

    try:
        stats = requests.get(f"{API_URL}/stats", timeout=3).json()
        st.metric("Total Predictions", stats.get("total_predictions", 0))
        st.metric("Predictions Today", stats.get("predictions_today", 0))
        if stats.get("user_accuracy"):
            st.metric("User-Rated Accuracy", f"{stats['user_accuracy']}%")

        if stats.get("top_predicted_classes"):
            st.markdown("**Most detected:**")
            for item in stats["top_predicted_classes"]:
                st.markdown(f"- {item['predicted_class'].replace('_', ' ')}: {item['count']}")
    except Exception:
        st.warning("API offline — start the backend server.")

    st.markdown("---")
    st.markdown("### ℹ️ About")
    st.markdown(
        "AI model trained on PlantDoc + PlantVillage datasets. "
        "Detects **28 disease classes** across 14 plant species."
    )
    st.markdown("**Model:** EfficientNet-B3")


# ==============================
# MAIN
# ==============================
st.markdown('<h1 class="main-title">🌿 Plant Disease Detector</h1>', unsafe_allow_html=True)
st.markdown(
    '<p class="subtitle">Upload a leaf image to identify diseases and get treatment recommendations.</p>',
    unsafe_allow_html=True
)

# Upload section
col_upload, col_result = st.columns([1, 1.4], gap="large")

with col_upload:
    input_method = st.radio("Select Image Source", ["Upload File", "Use Webcam"], horizontal=True)
    if input_method == "Upload File":
        uploaded_file = st.file_uploader(
            "Upload leaf image",
            type=["jpg", "jpeg", "png"],
            help="Take a clear, close-up photo of a single leaf."
        )
    else:
        uploaded_file = st.camera_input("Take a close-up photo")

    if uploaded_file:
        img = Image.open(uploaded_file)
        img_caption = "Captured leaf" if input_method == "Use Webcam" else "Uploaded leaf"
        st.image(img, caption=img_caption, use_container_width=True)

        analyze_btn = st.button("🔍 Analyze Leaf", use_container_width=True)
    else:
        if input_method == "Upload File":
            st.markdown("""
            <div style="border: 2px dashed #d1fae5; border-radius: 12px; padding: 3rem;
                        text-align: center; color: #6b7280; margin-top: 1rem;">
                📷<br><br>
                <strong>Drag & drop</strong> or click to upload<br>
                <small>JPG, PNG supported</small>
            </div>
            """, unsafe_allow_html=True)
        analyze_btn = False

with col_result:
    if uploaded_file and analyze_btn:
        with st.spinner("Analyzing leaf..."):
            try:
                uploaded_file.seek(0)
                files = {"file": (uploaded_file.name, uploaded_file, uploaded_file.type)}
                response = requests.post(
                    f"{API_URL}/predict",
                    files=files,
                    params={"use_tta": str(use_tta).lower()},
                    timeout=30
                )
                response.raise_for_status()
                data = response.json()

            except requests.exceptions.ConnectionError:
                st.error("Cannot connect to the API server. Make sure the backend is running on port 8000.")
                st.stop()
            except Exception as e:
                st.error(f"Error: {str(e)}")
                st.stop()

        pred   = data["prediction"]
        info   = data.get("disease_info", {})
        warning = data.get("warning")

        # Store in session state for feedback
        st.session_state["last_hash"]  = data.get("image_hash")
        st.session_state["last_class"] = pred["class"]
        st.session_state["result_data"] = data

        if warning:
            st.markdown(f'<div class="warning-box">⚠️ {warning}</div>', unsafe_allow_html=True)
        else:
            # Severity badge
            severity   = info.get("severity", "none") if info else "none"
            sev_color  = SEVERITY_COLOR.get(severity, "#6b7280")
            sev_label  = SEVERITY_LABEL.get(severity, severity)
            conf_level = pred.get("confidence_level", "medium")
            conf_color = CONFIDENCE_COLOR.get(conf_level, "#6b7280")

            display_name = info.get("display_name", pred["class"].replace("_", " ")) if info else pred["class"].replace("_", " ")

            # Main result
            st.markdown(f"""
            <div class="result-card">
                <div style="display:flex; justify-content:space-between; align-items:start;">
                    <div>
                        <div style="font-size:0.8rem; color:#6b7280; text-transform:uppercase; letter-spacing:0.05em;">Diagnosis</div>
                        <div class="disease-name">{display_name}</div>
                    </div>
                    <span style="background:{sev_color}22; color:{sev_color};
                                 border:1px solid {sev_color}44; border-radius:20px;
                                 padding:4px 12px; font-size:0.85rem; font-weight:500;">
                        {sev_label}
                    </span>
                </div>

                <div style="margin-top:1.2rem;">
                    <div style="display:flex; justify-content:space-between; font-size:0.9rem;">
                        <span style="color:#374151;">Confidence</span>
                        <span style="color:{conf_color}; font-weight:600;">{pred['confidence']}%</span>
                    </div>
                    <div class="confidence-bar-bg">
                        <div style="width:{pred['confidence']}%; background:{conf_color};
                                    height:8px; border-radius:4px; transition:width 0.5s;"></div>
                    </div>
                    <div style="font-size:0.75rem; color:#9ca3af; margin-top:2px;">
                        Method: {"TTA (5 passes)" if data.get("method") == "tta" else "Standard"} · Level: {conf_level}
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            # Alternatives
            if pred.get("alternatives"):
                with st.expander("Alternative predictions"):
                    for alt in pred["alternatives"]:
                        st.markdown(f"- **{alt['class'].replace('_', ' ')}** — {alt['confidence']}%")

            if info:
                plant = info.get("plant", "")
                cause = info.get("cause")
                description = info.get("description", "")

                if cause:
                    st.markdown(f"""
                    <div class="info-section" style="margin-top:0.8rem;">
                        <div class="section-header">Cause</div>
                        <div style="font-size:0.9rem; color:#374151;">
                            🧫 {cause}
                        </div>
                        <div style="font-size:0.85rem; color:#6b7280; margin-top:0.5rem;">{description}</div>
                    </div>
                    """, unsafe_allow_html=True)

                tabs = st.tabs(["💊 Treatment", "🔬 Symptoms", "🛡️ Prevention"])

                with tabs[0]:
                    for t in info.get("treatment", []):
                        st.markdown(f'<div class="treatment-item">{t}</div>', unsafe_allow_html=True)

                with tabs[1]:
                    syms = info.get("symptoms", [])
                    if syms:
                        for s in syms:
                            st.markdown(f'<div class="symptom-item">{s}</div>', unsafe_allow_html=True)
                    else:
                        st.markdown("No disease symptoms — plant appears healthy.")

                with tabs[2]:
                    for p in info.get("prevention", []):
                        st.markdown(f'<div class="prevention-item">{p}</div>', unsafe_allow_html=True)

            # Feedback
            st.markdown("---")
            st.markdown("**Was this diagnosis correct?**")
            fb_col1, fb_col2 = st.columns(2)
            with fb_col1:
                if st.button("👍 Yes", use_container_width=True):
                    image_hash = st.session_state.get("last_hash")
                    if image_hash:
                        requests.post(f"{API_URL}/feedback",
                                      params={"image_hash": image_hash, "correct": "true"})
                    st.success("Thanks for the feedback!")
            with fb_col2:
                if st.button("👎 No", use_container_width=True):
                    st.session_state["show_correction"] = True

            if st.session_state.get("show_correction"):
                correct_class = st.selectbox(
                    "What's the correct diagnosis?",
                    options=[""] + [c.replace("_", " ") for c in
                             requests.get(f"{API_URL}/diseases").json().keys()]
                )
                if correct_class and st.button("Submit correction"):
                    image_hash = st.session_state.get("last_hash")
                    cls_key = correct_class.replace(" ", "_")
                    requests.post(f"{API_URL}/feedback",
                                  params={"image_hash": image_hash, "correct": "false",
                                          "correct_class": cls_key})
                    st.success("Correction submitted. Thank you!")
                    st.session_state["show_correction"] = False

    elif not uploaded_file:
        st.markdown("""
        <div style="height:100%; display:flex; align-items:center; justify-content:center;
                    color:#9ca3af; padding:4rem 2rem; text-align:center;">
            <div>
                <div style="font-size:3rem;">🌱</div>
                <div style="font-size:1rem; margin-top:1rem;">
                    Upload or capture a leaf image to get started
                </div>
                <div style="font-size:0.85rem; margin-top:0.5rem; color:#d1d5db;">
                    Supports Apple, Tomato, Potato, Corn, Grape, and 10 more plants
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

# ==============================
# DISEASE ENCYCLOPEDIA
# ==============================
st.markdown("---")
with st.expander("📖 Disease Encyclopedia"):
    try:
        all_diseases = requests.get(f"{API_URL}/diseases", timeout=3).json()

        search = st.text_input("Search diseases", placeholder="e.g. Tomato, Blight...")
        plants = sorted(set(v["plant"] for v in all_diseases.values()))
        plant_filter = st.selectbox("Filter by plant", ["All"] + plants)

        filtered = {
            k: v for k, v in all_diseases.items()
            if (not search or search.lower() in k.lower() or search.lower() in v["plant"].lower())
            and (plant_filter == "All" or v["plant"] == plant_filter)
        }

        cols = st.columns(3)
        for i, (cls, info) in enumerate(filtered.items()):
            sev = info.get("severity", "none")
            color = SEVERITY_COLOR.get(sev, "#6b7280")
            with cols[i % 3]:
                st.markdown(f"""
                <div style="border:1px solid #e5e7eb; border-radius:8px; padding:0.8rem;
                             margin-bottom:0.6rem; border-left: 3px solid {color};">
                    <div style="font-weight:600; font-size:0.9rem;">{info['display_name']}</div>
                    <div style="font-size:0.78rem; color:#6b7280;">{info['plant']}</div>
                    <div style="font-size:0.75rem; color:{color}; margin-top:4px;">
                        {SEVERITY_LABEL.get(sev, sev)}
                    </div>
                </div>
                """, unsafe_allow_html=True)
    except Exception:
        st.warning("Start the backend server to load the disease encyclopedia.")
