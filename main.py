import json
import os
from datetime import datetime

MEMORY_FILE = "amir_memory.json"

def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

def save_memory(memory):
    with open(MEMORY_FILE, "w", encoding="utf-8") as f:
        json.dump(memory, f, ensure_ascii=False, indent=2)

def amir_ai():
    memory = load_memory()

    print("سلام امیر! من AMIR AI هستم.")
    print("دستیار شخصی تو آماده است.")

    while True:
        message = input("\nامیر: ").strip()

        if message.lower() in ["خروج", "exit"]:
            print("خدانگهدار امیر!")
            break

        if message == "حافظه":
            for item in memory:
                print(item["message"])
            continue

        if message.startswith("یادداشت "):
            memory.append({
                "message": message[8:],
                "date": datetime.now().isoformat()
            })
            save_memory(memory)
            print("ذخیره شد امیر!")
            continue

        print("پیامت دریافت شد. برای پاسخ هوشمند باید موتور هوش مصنوعی متصل شود.")

if __name__ == "__main__":
    amir_ai()
