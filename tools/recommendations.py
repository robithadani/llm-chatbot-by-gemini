def run(payload: dict) -> dict:
    topic = payload.get("topic", "general")
    tone = payload.get("tone", "formal")
    if topic == "study":
        content = "Gunakan metode Pomodoro (25/5), rangkum poin penting, dan buat flashcards. Fokus 1–2 konsep per sesi."
    elif topic == "travel":
        content = "Prioritaskan 3 tempat utama, cek transportasi lokal, dan siapkan plan B untuk cuaca."
    else:
        content = "Buat daftar 3 prioritas harian, alokasikan slot waktu, dan review di akhir hari."
    return {"title": "Recommendations", "content": f"({tone}) {content}"}
