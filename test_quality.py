from src.embedder import get_embeddings
from src.database import connect, search_chunks
from src.generator import generate_answer

GOOD_QUESTIONS = [
    "За сколько дней вернут деньги?",
    "Можно ли оплатить криптовалютой?",
    "Дают ли сертификат?",
    "Сколько человек в группе?",
]

BAD_QUESTIONS = [
    "Как приготовить борщ?",
    "Сколько стоит билет до Парижа?",
    "Есть ли у вас курс по Java?",
    "Есть ли общежитие для студентов?",
]

def check(client, questions):
    vectors = get_embeddings(questions)
    for question, vector in zip(questions, vectors):
        results = search_chunks(client, vector)
        print("-----")
        print("Вопрос:", question)
        print("Лучший distance:", round(results[0]["distance"], 3))
        print("Ответ:", generate_answer(question, results))

def main():
    client = connect()
    print("ХОРОШИЕ ВОПРОСЫ")
    check(client, GOOD_QUESTIONS)
    print("ПЛОХИЕ ВОПРОСЫ")
    check(client, BAD_QUESTIONS)
    client.close()

if __name__ == "__main__":
    main()