import os, io, base64, pathlib
from dotenv import load_dotenv
load_dotenv()
import streamlit as st
from services import llm, memory
from prompts import system_prompts
from tools import nutrition, recommendations


st.set_page_config(page_title="LLM Chatbot By Robith", page_icon="🤖")

st.title("🤖 LLM Chatbot - Gemini")
st.caption("Final Project • Streamlit + Gemini (text & vision) + tools + memory by Muhammad Robith Adani")

# Sidebar: config
with st.sidebar:
    st.header("⚙️ Configuration")
    use_case = st.selectbox(
        "Use case",
        ["Education Mentor", "Nutrition Coach", "Travel Assistant", "Personal Productivity"],
    )
    tone = st.selectbox("Tone", ["formal", "santai"])
    temperature = st.slider("Temperature", 0.0, 1.0, 0.6, 0.1)
    model_info = os.getenv("GEMINI_MODEL", "gemini-1.5-flash")
    st.write(f"**Model**: {model_info}")
    st.divider()
    st.subheader("Optional: Vision (image upload)")
    uploaded = st.file_uploader("Upload an image (food for nutrition coach, etc.)", type=["png","jpg","jpeg"])

# Session state for memory
if "session_id" not in st.session_state:
    st.session_state.session_id = memory.start_session()
if "messages" not in st.session_state:
    st.session_state.messages = []

SYSTEMS = {
    "Education Mentor": system_prompts.EDUCATION_SYSTEM,
    "Nutrition Coach": system_prompts.NUTRITION_SYSTEM,
    "Travel Assistant": system_prompts.TRAVEL_SYSTEM,
    "Personal Productivity": system_prompts.PRODUCTIVITY_SYSTEM,
}

AVAILABLE_TOOLS = {
    "nutrition": nutrition.run,
    "recommendations": recommendations.run,
}

def system_message():
    tmpl = SYSTEMS[use_case]
    return tmpl.format(tone=tone)

# Display chat
for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

user_input = st.chat_input("Tulis pertanyaan atau instruksi…")
if user_input:
    # Append user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    memory.append_message(st.session_state.session_id, "user", user_input)

    # Build prompt with system
    messages = [{"role": "system", "content": system_message()}] + st.session_state.messages

    # Handle vision if provided
    vision_text = None
    if uploaded is not None and use_case == "Nutrition Coach":
        img_bytes = uploaded.read()
        vision_prompt = "Describe foods and estimate total calories with ranges."
        model_reply = llm.generate_with_image(vision_prompt, img_bytes, mime_type=uploaded.type, temperature=temperature)
        vision_text = model_reply

    # Compose final prompt
    tool_blocks = []
    if use_case == "Nutrition Coach":
        # call nutrition tool (optionally using vision_text)
        tool_result = AVAILABLE_TOOLS["nutrition"]({"text": user_input, "vision_text": vision_text})
        tool_blocks.append(f"### 🧰 Tool Used: {tool_result['title']}\n{tool_result['content']}")

    elif use_case in ["Education Mentor", "Personal Productivity", "Travel Assistant"]:
        rec = AVAILABLE_TOOLS["recommendations"]({"topic": "study" if use_case=='Education Mentor' else ("travel" if use_case=='Travel Assistant' else "general"), "tone": tone})
        tool_blocks.append(f"### 🧰 Tool Used: {rec['title']}\n{rec['content']}")

    # Ask LLM
    assistant_text = llm.generate_text(messages, temperature=temperature)

    # Combine assistant + tool outputs
    final_answer = assistant_text
    if tool_blocks:
        final_answer += "\n\n---\n" + "\n\n".join(tool_blocks)

    st.session_state.messages.append({"role": "assistant", "content": final_answer})
    memory.append_message(st.session_state.session_id, "assistant", final_answer)

    with st.chat_message("assistant"):
        st.markdown(final_answer)

st.divider()
st.subheader("📚 Notes / Knowledge Base")
kb_path = pathlib.Path("data/sample_kb.md")
if kb_path.exists():
    st.markdown(kb_path.read_text(encoding="utf-8"))
else:
    st.write("_sample_kb.md missing_")

st.info("Tip: switch use case in the sidebar, try uploading a food photo for Nutrition Coach, then take screenshots for your deliverables.")
