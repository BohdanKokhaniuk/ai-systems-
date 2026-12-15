
import gradio as gr
from openai import OpenAI, APIConnectionError, APITimeoutError
import time

MODEL = "qwen2.5:3b"
TEMPERATURE = 0.2
MAX_TOKENS = 768
CONTEXT = 4096

client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",
    timeout=120.0,
    max_retries=0
)

SYSTEM_PROMPT = """
Ти навчальний помічник.
Створюй навчальні картки українською мовою.
Використовуй лише достовірні факти.
Не вигадуй терміни та визначення.
Не повторюй однакові питання.

Формат кожної картки:

### Картка 1
**Питання:** конкретне питання
**Відповідь:** коротка правильна відповідь

Приклад:
Питання: Яка столиця України?
Відповідь: Київ.

Якщо не знаєш відповіді, повідом про це.
"""


def generate_cards(topic, count):
    topic = (topic or "").strip()

    if not topic:
        yield "Введіть навчальну тему.", "Помилка введення"
        return

    if len(topic) > 500:
        yield "Тема не повинна перевищувати 500 символів.", "Помилка введення"
        return

    count = int(count)
    start = time.perf_counter()

    yield "Генерація навчальних карток...", "Очікування відповіді моделі"

    try:
        stream = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "system",
                    "content": SYSTEM_PROMPT
                },
                {
                    "role": "user",
                    "content": (
                        f"Створи рівно {count} навчальних "
                        f"карток на тему: {topic}"
                    )
                }
            ],
            temperature=TEMPERATURE,
            max_tokens=MAX_TOKENS,
            stream=True
        )

        answer = ""

        for chunk in stream:
            if chunk.choices:
                text = chunk.choices[0].delta.content

                if text:
                    answer += text
                    yield answer, "Модель генерує відповідь..."

        if not answer.strip():
            yield "Модель повернула порожню відповідь.", "Помилка відповіді"
            return

        elapsed = time.perf_counter() - start

        yield answer, f"Готово! Час генерації: {elapsed:.2f} с"

    except APITimeoutError:
        yield "Перевищено час очікування. Спробуйте ще раз.", "Тайм-аут"

    except APIConnectionError:
        yield "Не вдалося підключитися до Ollama. Перевірте, чи сервер запущений.", "Помилка сервера"

    except Exception as e:
        yield f"Не вдалося отримати відповідь: {e}", "Помилка"


with gr.Blocks(title="AI Flashcards") as demo:

    gr.Markdown(
        """
        # AI Flashcards
        ### Генератор навчальних карток

        Введіть тему та виберіть кількість карток.
        Застосунок працює на локальній моделі Qwen2.5:3b.
        """
    )

    with gr.Row():

        with gr.Column(scale=1):

            topic = gr.Textbox(
                label="Навчальна тема",
                placeholder="Наприклад: основи Python",
                lines=3
            )

            count = gr.Slider(
                minimum=1,
                maximum=5,
                value=3,
                step=1,
                label="Кількість карток"
            )

            generate = gr.Button(
                "Згенерувати картки",
                variant="primary"
            )

            clear = gr.Button("Очистити")

            gr.Markdown(
                """
                ### Параметри моделі

                - Модель: Qwen2.5:3b
                - Temperature: 0.2
                - Max tokens: 768
                - Контекст: 4096 (цільовий)
                - Streaming: увімкнено
                """
            )

        with gr.Column(scale=2):

            gr.Markdown("## Навчальні картки")

            output = gr.Markdown(
                "Тут з'являться згенеровані картки."
            )

            status = gr.Textbox(
                label="Статус",
                interactive=False
            )

    gr.Examples(
        examples=[
            ["Основи Python", 3],
            ["Фотосинтез", 3],
            ["Закони Ньютона", 3],
            ["Комп'ютерні мережі", 4]
        ],
        inputs=[topic, count]
    )

    gr.Markdown(
        """
        **Увага:** штучний інтелект може помилятися.
        Перевіряйте навчальну інформацію за надійними джерелами.

        Лабораторна робота №4 — Системи штучного інтелекту.
        """
    )

    generate.click(
        fn=generate_cards,
        inputs=[topic, count],
        outputs=[output, status]
    )

    clear.click(
        fn=lambda: ("", 3, "Тут з'являться картки.", ""),
        outputs=[topic, count, output, status]
    )

demo.queue()

if __name__ == "__main__":
    demo.launch(
        server_name="127.0.0.1",
        server_port=7860,
        inbrowser=True,
        share=False
    )
