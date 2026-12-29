from src.embedder import client

MODEL = "gemini-3.5-flash-lite"

MAX_DISTANCE = 0.4

SYSTEM_PROMPT = """Ты помощник онлайн-школы «Северный Код».
Отвечай на вопрос только по контексту, который дан в сообщении.
Не придумывай факты и не используй свои знания.
Если в контексте нет ответа, напиши: «В документах нет ответа на этот вопрос».
После каждого факта указывай в квадратных скобках id чанка, из которого он взят.
Отвечай на русском, коротко и понятно."""


def build_context(chunks):
    parts = []
    for chunk in chunks:
        parts.append(f"[{chunk['chunk_id']}]\n{chunk['text']}")
    return "\n\n".join(parts)


def generate_answer(question, chunks):
    if chunks[0]["distance"] > MAX_DISTANCE:
        return "Не нашёл в документах ничего похожего на ваш вопрос."
    context = build_context(chunks)
    response = client.chat.completions.create(
        model=MODEL,
        messages = [
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Контекст: {context}, \n Вопрос: {question}"},
        ]
    )
    return response.choices[0].message.content


def generate_without_context(question):
    response = client.chat.completions.create(
        model=MODEL,
        messages = [
            {"role": "user", "content": f"Вопрос: {question}"},
        ]
    )
    return response.choices[0].message.content

if __name__ == "__main__":
    chunks = [
        {"chunk_id": "04_refund_17", "text": "Деньги перечисляются в течение 10 рабочих дней."},
        {"chunk_id": "08_faq_4", "text": "Учиться можно с 14 лет."},
    ]

    print(generate_without_context("За сколько дней вернут деньги?"))