"""
Disease knowledge base.
Maps unified class names (from label_map.json) to
actionable diagnostic and treatment information.
"""

KNOWLEDGE_BASE = {
    "Apple_Healthy": {
        "display_name": "Apple — Healthy",
        "plant": "Apple",
        "status": "healthy",
        "cause": None,
        "description": "The leaf shows no signs of disease. Continue standard care.",
        "symptoms": [],
        "treatment": ["Maintain regular watering schedule", "Monitor for early signs of disease", "Ensure good air circulation"],
        "prevention": ["Prune overcrowded branches", "Remove fallen leaves", "Apply balanced fertilizer"],
        "severity": "none",
        "spread_risk": "none"
    },
    "Apple_Scab": {
        "display_name": "Apple Scab",
        "plant": "Apple",
        "status": "diseased",
        "cause": "Venturia inaequalis (fungus)",
        "description": "Apple scab is one of the most common and damaging diseases of apple trees worldwide. It thrives in cool, wet spring conditions.",
        "symptoms": ["Olive-green to brown spots on leaves", "Velvety texture on spots", "Distorted or curled leaves", "Premature leaf drop"],
        "treatment": ["Remove and destroy infected leaves", "Apply fungicide (myclobutanil or captan)", "Spray every 7–10 days during wet weather", "Thin fruit clusters for air circulation"],
        "prevention": ["Plant scab-resistant varieties", "Rake and destroy fallen leaves in autumn", "Avoid overhead irrigation", "Apply dormant spray before bud break"],
        "severity": "high",
        "spread_risk": "high"
    },
    "Apple_Rust": {
        "display_name": "Apple Cedar Rust",
        "plant": "Apple",
        "status": "diseased",
        "cause": "Gymnosporangium juniperi-virginianae (fungus)",
        "description": "Cedar apple rust requires two hosts to complete its life cycle: apple trees and eastern red cedar or other junipers.",
        "symptoms": ["Bright orange-yellow spots on upper leaf surface", "Tube-like growths on leaf underside", "Premature defoliation", "Reduced fruit quality"],
        "treatment": ["Apply fungicide (myclobutanil) at bud break", "Remove nearby cedar/juniper hosts if possible", "Repeat fungicide every 7–10 days during spring"],
        "prevention": ["Plant rust-resistant apple varieties", "Remove galls from cedar trees in late winter", "Maintain distance from juniper hosts"],
        "severity": "medium",
        "spread_risk": "medium"
    },
    "BellPepper_Healthy": {
        "display_name": "Bell Pepper — Healthy",
        "plant": "Bell Pepper",
        "status": "healthy",
        "cause": None,
        "description": "Leaf appears healthy with no signs of disease.",
        "symptoms": [],
        "treatment": ["Continue regular care"],
        "prevention": ["Rotate crops annually", "Water at base, avoid wetting foliage"],
        "severity": "none",
        "spread_risk": "none"
    },
    "BellPepper_Bacterial_Spot": {
        "display_name": "Bell Pepper Bacterial Spot",
        "plant": "Bell Pepper",
        "status": "diseased",
        "cause": "Xanthomonas campestris pv. vesicatoria (bacteria)",
        "description": "Bacterial spot is a destructive disease affecting peppers and tomatoes, particularly in warm, wet conditions.",
        "symptoms": ["Small water-soaked spots on leaves", "Spots turn dark brown with yellow halo", "Lesions may have greasy appearance", "Severe defoliation in humid conditions"],
        "treatment": ["Remove infected plant material", "Apply copper-based bactericide", "Avoid working with plants when wet", "Improve air circulation"],
        "prevention": ["Use certified disease-free seeds", "Practice crop rotation (3 years)", "Avoid overhead irrigation", "Sanitize tools between plants"],
        "severity": "high",
        "spread_risk": "high"
    },
    "Blueberry_Healthy": {
        "display_name": "Blueberry — Healthy",
        "plant": "Blueberry",
        "status": "healthy",
        "cause": None,
        "description": "Leaf appears healthy.",
        "symptoms": [],
        "treatment": ["Maintain acidic soil pH (4.5–5.5)", "Regular mulching"],
        "prevention": ["Prune for air circulation", "Test soil pH annually"],
        "severity": "none",
        "spread_risk": "none"
    },
    "Cherry_Healthy": {
        "display_name": "Cherry — Healthy",
        "plant": "Cherry",
        "status": "healthy",
        "cause": None,
        "description": "Leaf appears healthy.",
        "symptoms": [],
        "treatment": ["Continue standard care"],
        "prevention": ["Monitor for brown rot and powdery mildew"],
        "severity": "none",
        "spread_risk": "none"
    },
    "Corn_Gray_Leaf_Spot": {
        "display_name": "Corn Gray Leaf Spot",
        "plant": "Corn (Maize)",
        "status": "diseased",
        "cause": "Cercospora zeae-maydis (fungus)",
        "description": "Gray leaf spot is one of the most yield-limiting diseases of corn globally, favored by warm and humid conditions.",
        "symptoms": ["Rectangular gray to tan lesions parallel to leaf veins", "Lesions have distinct parallel edges", "Lesions may merge, causing large dead areas", "Lower leaves infected first"],
        "treatment": ["Apply strobilurin or triazole fungicide", "Time application at early tasseling", "Scout fields regularly during summer"],
        "prevention": ["Plant resistant hybrids", "Rotate with non-host crops", "Manage crop residue (plow under)", "Avoid fields with heavy disease history"],
        "severity": "high",
        "spread_risk": "high"
    },
    "Corn_Northern_Leaf_Blight": {
        "display_name": "Corn Northern Leaf Blight",
        "plant": "Corn (Maize)",
        "status": "diseased",
        "cause": "Setosphaeria turcica (fungus)",
        "description": "Northern leaf blight can cause significant yield losses (up to 50%) when infection occurs before tasseling.",
        "symptoms": ["Long elliptical gray-green lesions (1–6 inches)", "Lesions turn tan with dark borders", "Sporulation causes grayish appearance", "Starts on lower leaves, moves up"],
        "treatment": ["Apply fungicide (propiconazole, azoxystrobin) at VT/R1 stage", "Ensure proper plant nutrition", "Remove severely infected plants"],
        "prevention": ["Plant tolerant hybrids", "Crop rotation", "Tillage to reduce residue", "Avoid late planting in high-risk areas"],
        "severity": "high",
        "spread_risk": "high"
    },
    "Corn_Rust": {
        "display_name": "Corn Common Rust",
        "plant": "Corn (Maize)",
        "status": "diseased",
        "cause": "Puccinia sorghi (fungus)",
        "description": "Common rust is widespread and can cause significant yield losses in susceptible hybrids when infection occurs early.",
        "symptoms": ["Cinnamon-brown powdery pustules on both leaf surfaces", "Pustules turn dark brown/black late season", "Severe infection causes premature death"],
        "treatment": ["Apply fungicide if significant rust before tasseling", "Triazole fungicides are most effective"],
        "prevention": ["Plant resistant hybrids (most effective strategy)", "Early planting to avoid peak spore dispersal"],
        "severity": "medium",
        "spread_risk": "high"
    },
    "Grape_Healthy": {
        "display_name": "Grape — Healthy",
        "plant": "Grape",
        "status": "healthy",
        "cause": None,
        "description": "Leaf appears healthy.",
        "symptoms": [],
        "treatment": ["Continue regular canopy management"],
        "prevention": ["Monitor for powdery mildew and downy mildew"],
        "severity": "none",
        "spread_risk": "none"
    },
    "Grape_Black_Rot": {
        "display_name": "Grape Black Rot",
        "plant": "Grape",
        "status": "diseased",
        "cause": "Guignardia bidwellii (fungus)",
        "description": "Black rot is one of the most destructive grape diseases in warm, humid regions. Can destroy entire crops if unmanaged.",
        "symptoms": ["Circular brown spots with dark borders on leaves", "Black fruiting bodies (pycnidia) in spots", "Infected berries shrivel into hard black mummies", "Shoot lesions possible"],
        "treatment": ["Apply fungicide (myclobutanil, mancozeb) from budbreak", "Remove and destroy mummified berries", "Prune infected wood during dormancy"],
        "prevention": ["Remove all mummified fruit and dead wood", "Improve canopy air circulation", "Apply protectant fungicide before rain"],
        "severity": "high",
        "spread_risk": "high"
    },
    "Peach_Healthy": {
        "display_name": "Peach — Healthy",
        "plant": "Peach",
        "status": "healthy",
        "cause": None,
        "description": "Leaf appears healthy.",
        "symptoms": [],
        "treatment": ["Continue standard care"],
        "prevention": ["Monitor for peach leaf curl and brown rot"],
        "severity": "none",
        "spread_risk": "none"
    },
    "Potato_Early_Blight": {
        "display_name": "Potato Early Blight",
        "plant": "Potato",
        "status": "diseased",
        "cause": "Alternaria solani (fungus)",
        "description": "Early blight is a common fungal disease that primarily affects older, stressed potato plants. Can cause significant defoliation.",
        "symptoms": ["Dark brown spots with concentric rings (target-board pattern)", "Yellow halo surrounding spots", "Lesions first appear on lower/older leaves", "Premature defoliation reduces tuber yield"],
        "treatment": ["Apply fungicide (chlorothalonil, mancozeb, or azoxystrobin)", "Remove heavily infected lower leaves", "Ensure adequate nutrition — stressed plants are more susceptible", "Irrigate in morning so leaves dry quickly"],
        "prevention": ["Rotate crops (3-year cycle)", "Plant certified disease-free seed tubers", "Avoid excessive nitrogen fertilization", "Hill plants to protect tubers"],
        "severity": "medium",
        "spread_risk": "medium"
    },
    "Potato_Late_Blight": {
        "display_name": "Potato Late Blight",
        "plant": "Potato",
        "status": "diseased",
        "cause": "Phytophthora infestans (oomycete)",
        "description": "Late blight is the most devastating potato disease, historically responsible for the Irish Potato Famine. Spreads extremely rapidly in cool, wet conditions.",
        "symptoms": ["Water-soaked, pale green lesions that quickly turn brown/black", "White mold on leaf underside in humid conditions", "Dark sunken lesions on stems", "Tubers show reddish-brown rot under skin"],
        "treatment": ["Apply fungicide IMMEDIATELY (metalaxyl, chlorothalonil, or cymoxanil)", "Remove and destroy ALL infected plant material — do not compost", "Harvest tubers promptly if disease is severe", "Burn or bury infected material away from garden"],
        "prevention": ["Plant resistant varieties", "Monitor weather — blight favors cool (10–20°C) and wet conditions", "Use certified disease-free seed tubers", "Avoid overhead irrigation", "Hill plants to protect tubers"],
        "severity": "critical",
        "spread_risk": "critical"
    },
    "Raspberry_Healthy": {
        "display_name": "Raspberry — Healthy",
        "plant": "Raspberry",
        "status": "healthy",
        "cause": None,
        "description": "Leaf appears healthy.",
        "symptoms": [],
        "treatment": ["Continue regular care"],
        "prevention": ["Monitor for cane diseases and spider mites"],
        "severity": "none",
        "spread_risk": "none"
    },
    "Soybean_Healthy": {
        "display_name": "Soybean — Healthy",
        "plant": "Soybean",
        "status": "healthy",
        "cause": None,
        "description": "Leaf appears healthy.",
        "symptoms": [],
        "treatment": ["Continue regular care"],
        "prevention": ["Scout for soybean rust and sudden death syndrome"],
        "severity": "none",
        "spread_risk": "none"
    },
    "Squash_Powdery_Mildew": {
        "display_name": "Squash Powdery Mildew",
        "plant": "Squash",
        "status": "diseased",
        "cause": "Podosphaera xanthii (fungus)",
        "description": "Powdery mildew is one of the most easily recognizable plant diseases. Unlike most fungi, it thrives in warm, dry conditions with high humidity.",
        "symptoms": ["White powdery spots on upper leaf surface", "Spots enlarge to cover entire leaf", "Affected leaves may yellow and die", "Stems and fruit may also be affected"],
        "treatment": ["Apply potassium bicarbonate or neem oil spray", "Use sulfur-based fungicide for severe cases", "Remove and destroy heavily infected leaves", "Improve air circulation"],
        "prevention": ["Plant resistant varieties", "Space plants adequately", "Avoid excessive nitrogen fertilization", "Water in morning, not evening"],
        "severity": "medium",
        "spread_risk": "high"
    },
    "Strawberry_Healthy": {
        "display_name": "Strawberry — Healthy",
        "plant": "Strawberry",
        "status": "healthy",
        "cause": None,
        "description": "Leaf appears healthy.",
        "symptoms": [],
        "treatment": ["Continue regular care"],
        "prevention": ["Monitor for gray mold and leaf scorch"],
        "severity": "none",
        "spread_risk": "none"
    },
    "Tomato_Early_Blight": {
        "display_name": "Tomato Early Blight",
        "plant": "Tomato",
        "status": "diseased",
        "cause": "Alternaria solani (fungus)",
        "description": "Early blight is among the most common tomato diseases. Symptoms typically appear on older lower leaves first.",
        "symptoms": ["Dark brown spots with concentric rings", "Yellow tissue surrounding lesions", "Lower leaves infected first", "Defoliation reduces fruit quality"],
        "treatment": ["Apply fungicide (chlorothalonil or mancozeb)", "Remove and destroy infected leaves", "Stake plants for better air circulation", "Mulch to prevent soil splash"],
        "prevention": ["Rotate crops", "Plant resistant varieties", "Avoid wetting foliage when watering", "Remove plant debris after harvest"],
        "severity": "medium",
        "spread_risk": "medium"
    },
    "Tomato_Septoria_Leaf_Spot": {
        "display_name": "Tomato Septoria Leaf Spot",
        "plant": "Tomato",
        "status": "diseased",
        "cause": "Septoria lycopersici (fungus)",
        "description": "Septoria leaf spot is one of the most common diseases of tomato foliage and can cause extensive defoliation.",
        "symptoms": ["Many small circular spots with dark borders and light gray centers", "Tiny black dots (pycnidia) visible in spot centers", "Lower leaves affected first", "Rapid defoliation in wet weather"],
        "treatment": ["Apply fungicide (chlorothalonil, mancozeb, or copper)", "Remove infected leaves immediately", "Avoid overhead watering"],
        "prevention": ["Crop rotation (3 years)", "Stake and prune for air circulation", "Mulch soil surface", "Avoid working with wet plants"],
        "severity": "medium",
        "spread_risk": "high"
    },
    "Tomato_Healthy": {
        "display_name": "Tomato — Healthy",
        "plant": "Tomato",
        "status": "healthy",
        "cause": None,
        "description": "Leaf appears healthy.",
        "symptoms": [],
        "treatment": ["Continue regular care"],
        "prevention": ["Scout regularly for early blight, septoria, and bacterial spot"],
        "severity": "none",
        "spread_risk": "none"
    },
    "Tomato_Bacterial_Spot": {
        "display_name": "Tomato Bacterial Spot",
        "plant": "Tomato",
        "status": "diseased",
        "cause": "Xanthomonas vesicatoria (bacteria)",
        "description": "Bacterial spot can affect all above-ground parts of the tomato plant and causes significant economic losses.",
        "symptoms": ["Small water-soaked spots on leaves", "Spots turn dark brown with yellow halo", "Spots may have greasy appearance", "Fruit develops raised scab-like spots"],
        "treatment": ["Apply copper-based bactericide + mancozeb mixture", "Remove infected plant material", "Avoid working with wet plants"],
        "prevention": ["Use disease-free certified seed", "Crop rotation (3 years)", "Drip irrigation instead of overhead", "Sanitize stakes and tools"],
        "severity": "high",
        "spread_risk": "high"
    },
    "Tomato_Late_Blight": {
        "display_name": "Tomato Late Blight",
        "plant": "Tomato",
        "status": "diseased",
        "cause": "Phytophthora infestans (oomycete)",
        "description": "Same pathogen as potato late blight. Extremely destructive and spreads rapidly in cool, wet conditions.",
        "symptoms": ["Greasy gray-green water-soaked lesions on leaves", "White mold on undersides of leaves", "Brown-black lesions on stems", "Fruit develops large greasy brown spots"],
        "treatment": ["Apply fungicide immediately (metalaxyl or chlorothalonil)", "Remove and destroy infected material", "Do not compost infected plants"],
        "prevention": ["Plant resistant varieties", "Avoid overhead watering", "Improve air circulation", "Scout during cool wet weather"],
        "severity": "critical",
        "spread_risk": "critical"
    },
    "Tomato_Mosaic_Virus": {
        "display_name": "Tomato Mosaic Virus",
        "plant": "Tomato",
        "status": "diseased",
        "cause": "Tomato Mosaic Virus (ToMV) — virus",
        "description": "Tomato mosaic virus is highly stable and can persist in soil and on surfaces for up to 2 years. Spreads through contact.",
        "symptoms": ["Mottled light and dark green pattern on leaves", "Leaves may be distorted or curled", "Stunted plant growth", "Reduced fruit set and quality"],
        "treatment": ["No cure — remove and destroy infected plants", "Wash hands thoroughly after handling infected plants", "Disinfect tools with bleach solution (10%)", "Control aphids which spread the virus"],
        "prevention": ["Use certified virus-free seeds or transplants", "Do not use tobacco products near plants (TMV reservoir)", "Control aphid populations", "Wash hands before handling plants"],
        "severity": "high",
        "spread_risk": "high"
    },
    "Tomato_Yellow_Leaf_Curl": {
        "display_name": "Tomato Yellow Leaf Curl Virus",
        "plant": "Tomato",
        "status": "diseased",
        "cause": "Tomato Yellow Leaf Curl Virus (TYLCV) — transmitted by whiteflies",
        "description": "TYLCV is one of the most damaging viruses affecting tomatoes worldwide. It is spread by the silverleaf whitefly.",
        "symptoms": ["Upward curling of leaf margins", "Yellowing of leaf edges", "Stunted plant growth", "Reduced flowering and fruit set"],
        "treatment": ["No cure — remove and destroy infected plants", "Immediately control whitefly population with insecticide", "Use sticky yellow traps to monitor whiteflies"],
        "prevention": ["Plant resistant varieties (key strategy)", "Use reflective mulch to repel whiteflies", "Install insect-proof screens in greenhouse", "Scout for whiteflies regularly"],
        "severity": "critical",
        "spread_risk": "critical"
    },
    "Tomato_Leaf_Mold": {
        "display_name": "Tomato Leaf Mold",
        "plant": "Tomato",
        "status": "diseased",
        "cause": "Passalora fulva (fungus)",
        "description": "Leaf mold primarily affects tomatoes grown in greenhouses or humid environments. It rarely affects fruit directly.",
        "symptoms": ["Pale green to yellow spots on upper leaf surface", "Olive-green to gray-brown velvety mold on leaf underside", "Infected leaves may wither and die", "Severe cases cause defoliation"],
        "treatment": ["Improve greenhouse ventilation", "Reduce humidity below 85%", "Apply fungicide (chlorothalonil or mancozeb)", "Remove infected leaves"],
        "prevention": ["Plant resistant varieties", "Maintain good air circulation", "Avoid wetting foliage", "Space plants adequately"],
        "severity": "medium",
        "spread_risk": "medium"
    },
    "Tomato_Spider_Mites": {
        "display_name": "Tomato Spider Mites",
        "plant": "Tomato",
        "status": "diseased",
        "cause": "Tetranychus urticae (two-spotted spider mite — pest)",
        "description": "Spider mites are not a disease but a pest infestation. They thrive in hot, dry conditions and can rapidly build large populations.",
        "symptoms": ["Fine stippling or bronzing on upper leaf surface", "Fine silky webbing on leaves and stems", "Leaves may turn yellow then brown", "Tiny moving dots visible on leaf underside"],
        "treatment": ["Apply miticide (abamectin or bifenazate)", "Use insecticidal soap or neem oil for mild cases", "Introduce predatory mites (Phytoseiulus persimilis)", "Increase humidity — mites dislike moisture"],
        "prevention": ["Avoid water stress — stressed plants are more vulnerable", "Avoid excessive nitrogen", "Monitor plants regularly in hot weather", "Keep area weed-free"],
        "severity": "medium",
        "spread_risk": "high"
    }
}


def get_disease_info(class_name: str):
    return KNOWLEDGE_BASE.get(class_name)


def get_all_diseases():
    return {
        k: {
            "display_name": v["display_name"],
            "plant": v["plant"],
            "status": v["status"],
            "severity": v["severity"]
        }
        for k, v in KNOWLEDGE_BASE.items()
    }
