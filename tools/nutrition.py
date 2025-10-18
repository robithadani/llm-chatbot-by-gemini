from typing import Optional, Dict

def _heuristic_calorie_estimate(meal_desc: str) -> str:
    meal = meal_desc.lower()
    # very simple heuristic for demo
    base = 250
    if any(x in meal for x in ["nasi", "rice", "pasta", "noodle"]):
        base += 150
    if any(x in meal for x in ["ayam", "chicken", "beef", "daging", "egg", "telur"]):
        base += 180
    if any(x in meal for x in ["goreng", "fried", "santan", "cream"]):
        base += 120
    if any(x in meal for x in ["salad", "sayur", "vegetable", "buah", "fruit"]):
        base -= 60
    return f"Estimated ~{base-80}–{base+80} kcal (heuristic)."

def run(payload: Dict) -> Dict:
    """Nutrition tool.
    payload may include:
    - text: meal description
    - vision_text: result from vision model (optional)
    """
    meal_text = payload.get("vision_text") or payload.get("text") or "(no description)"
    est = _heuristic_calorie_estimate(meal_text)
    tips = "Minum air putih, tambah sayur, kurangi goreng – porsi seimbang."
    return {
        "title": "Nutrition Analysis",
        "content": f"{meal_text}\n\n{est}\nTips: {tips}"
    }
