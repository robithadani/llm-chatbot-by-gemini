import json, os, uuid, time
from typing import List, Dict

MEM_DIR = ".memory"
MEM_FILE = os.path.join(MEM_DIR, "memory.json")
os.makedirs(MEM_DIR, exist_ok=True)

def _load() -> Dict:
    if not os.path.exists(MEM_FILE):
        return {"conversations": {}}
    with open(MEM_FILE, "r", encoding="utf-8") as f:
        return json.load(f)

def _save(data: Dict):
    with open(MEM_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def start_session() -> str:
    data = _load()
    sid = str(uuid.uuid4())
    data["conversations"][sid] = []
    _save(data)
    return sid

def append_message(session_id: str, role: str, content: str):
    data = _load()
    convo = data["conversations"].setdefault(session_id, [])
    convo.append({"ts": int(time.time()), "role": role, "content": content})
    _save(data)

def get_history(session_id: str) -> List[Dict]:
    data = _load()
    return data["conversations"].get(session_id, [])
