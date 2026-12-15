
import sys
import json
import time
from openai import OpenAI

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",
    timeout=120.0
)

model = sys.argv[1] if len(sys.argv) > 1 else "qwen2.5:3b"
label = sys.argv[2] if len(sys.argv) > 2 else "before"

prompts = [
    "Створи 3 навчальні картки про фотосинтез.",
    "Створи 3 навчальні картки про закони Ньютона.",
    "Створи 3 навчальні картки про Python.",
    "Створи 3 навчальні картки про штучний інтелект.",
    "Створи 3 навчальні картки про Київську Русь.",
    "Створи 3 навчальні картки про будову клітини.",
    "Створи 3 навчальні картки про квадратні рівняння.",
    "Створи 3 навчальні картки про комп'ютерні мережі.",
    "Створи 3 навчальні картки про Present Simple.",
    "Створи 3 навчальні картки про машинне навчання."
]

results = []

for i, prompt in enumerate(prompts, 1):
    print(f"Test {i}/10...", flush=True)
    start = time.perf_counter()

    try:
        response = client.chat.completions.create(
            model=model,
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Ти навчальний помічник. "
                        "Відповідай українською мовою. "
                        "Формат: питання та коротка відповідь. "
                        "Надавай точну інформацію."
                    )
                },
                {"role": "user", "content": prompt}
            ],
            temperature=0.2,
            max_tokens=512
        )

        answer = response.choices[0].message.content
        error = None

    except Exception as e:
        answer = None
        error = str(e)

    results.append({
        "model": model,
        "label": label,
        "test": i,
        "prompt": prompt,
        "answer": answer,
        "error": error,
        "time_seconds": round(time.perf_counter() - start, 2)
    })

    with open(f"quality_{label}.json", "w", encoding="utf-8") as f:
        json.dump(results, f, ensure_ascii=False, indent=2)

print(f"Done! Results: quality_{label}.json")
