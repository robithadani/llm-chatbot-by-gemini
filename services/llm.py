import os
from dotenv import load_dotenv
import google.generativeai as genai

PREFERRED = [
    "gemini-2.5-flash",
    "gemini-2.0-flash",
    "gemini-2.5-pro",
]

def _configure():
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        return None, None
    genai.configure(api_key=api_key)
    return genai, os.getenv("GEMINI_MODEL")

def _resolve_model_name(genai_mod, requested: str | None):
    # minta list model yang support generateContent
    try:
        models = list(genai_mod.list_models())
        supported = {
            m.name.split("/")[-1]
            for m in models
            if "generateContent" in getattr(m, "supported_generation_methods", [])
            or "generateContent" in getattr(m, "supportedGenerationMethods", [])
        }
    except Exception:
        # kalau list gagal, pakai preferensi default saja
        supported = set(PREFERRED)

    # 1) kalau user set dan tersedia -> pakai
    if requested and requested in supported:
        return requested
    # 2) fallback ke yang tersedia pertama
    for m in PREFERRED:
        if m in supported:
            return m
    # 3) terakhir, kembalikan requested apa adanya
    return requested or "gemini-1.5-flash-001"

def get_model():
    genai_mod, requested = _configure()
    if not genai_mod:
        return None, None
    model_name = _resolve_model_name(genai_mod, requested)
    return genai_mod.GenerativeModel(model_name), model_name

def generate_text(messages, temperature=0.7):
    model, name = get_model()
    if model is None:
        return "[Gemini API key missing] Set GEMINI_API_KEY di .env."
    text = "\n\n".join([f"{m['role'].upper()}: {m['content']}" for m in messages])
    resp = model.generate_content(text, generation_config={"temperature": temperature})
    return resp.text

def generate_with_image(prompt, image_bytes, mime_type="image/png", temperature=0.6):
    model, name = get_model()
    if model is None:
        return "[Gemini API key missing] Set GEMINI_API_KEY di .env."
    parts = [prompt, {"mime_type": mime_type, "data": image_bytes}]
    resp = model.generate_content(parts, generation_config={"temperature": temperature})
    return resp.text
