# LLM-Based Chatbot with Gemini API (Final Project)

A configurable AI chatbot using Google's Gemini API with a Streamlit UI. Includes example use cases (Education Mentor, Nutrition Coach, Personal Assistant, Travel Assistant), optional image analysis (Vision), lightweight memory, and a simple tools system for external/structured functions.

## ✨ Features
- **Use cases**: Education bot, Nutrition coach, Travel assistant, Personal productivity assistant
- **Configurable parameters**: tone (formal/santai), domain knowledge, system prompt, temperature
- **Gemini integration**: Text + optional **Vision** (analyze images like meals)
- **Memory**: session-based + optional lightweight JSON persistence
- **Tools**: easily extend with Python functions; comes with `nutrition` and `recommendations` examples
- **Deliverables**: Ready to screenshot the UI & upload to GitHub

---

## 🚀 Quickstart

### 1) Create environment
```bash
python -m venv .venv
source .venv/bin/activate  # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 2) Configure keys
Copy `.env.example` to `.env` and set your key:
```
GEMINI_API_KEY=your_google_generative_ai_key
GEMINI_MODEL=gemini-1.5-flash
```

> You can use `gemini-1.5-pro` for higher quality. Make sure your key has access.
> Install the key from Google AI Studio or Vertex AI depending on your setup.

### 3) Run the app
```bash
streamlit run app.py
```

Open the local URL shown in the terminal.

---

## 📸 What to Screenshot
- The **home chat screen** sending a prompt
- The **sidebar** with configurable parameters
- An example **Nutrition Coach** run (optionally with an uploaded food image)
- (Optional) A **tool call** section in the assistant reply

---

## 🧠 Repo structure
```
.
├─ app.py                         # Streamlit UI
├─ prompts/
│  └─ system_prompts.py           # System prompt templates
├─ services/
│  ├─ llm.py                      # Gemini client (text + vision)
│  └─ memory.py                   # Simple JSON memory store
├─ tools/
│  ├─ nutrition.py                # Example tool (text or vision-assisted)
│  └─ recommendations.py          # Simple rule-based recs
├─ data/
│  └─ sample_kb.md                # Example domain notes
├─ requirements.txt
├─ .env.example
├─ .gitignore
└─ LICENSE
```

---

## 🔧 Extending with new tools
Add a file in `tools/` with a callable signature like:
```python
def run(payload: dict) -> dict:
    """
    payload: free-form dict from the app
    returns: { "title": str, "content": str }
    """
    # your logic
    return {"title": "Tool Name", "content": "Result text"}
```

Then register it in `app.py` under `AVAILABLE_TOOLS`.

---

## ❗ Notes
- The app stores lightweight memory under `.memory/memory.json` (ignored by git).
- If Vision is used, ensure your model supports images and your key has permissions.
- The demo nutrition tool works **without** external paid APIs. It can estimate calories via LLM or a simple heuristic if the LLM is unavailable.

---

## 📝 License
MIT
