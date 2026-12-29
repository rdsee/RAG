from src.embedder import get_embeddings
from src.database import connect, search_chunks
from src.generator import generate_answer, generate_without_context

QUESTIONS = [
    "За сколько дней вернут деньги?",
    "Можно ли платить частями?",
    "Со скольки лет можно учиться?",
    "Что делать, если пропустил занятие?",
    "Кто преподаёт Python?",
    "Как приготовить борщ?",
]

def main():
    vectors = get_embeddings(QUESTIONS)
    client = connect()

    for question, vector in zip(QUESTIONS, vectors):
        print("==========")
        print("Вопрос:", question)
        results = search_chunks(client, vector)
        print("--- БЕЗ ПОИСКА:")
        print(generate_without_context(question))
        print("--- С ПОИСКОМ:")
        print(generate_answer(question, results))

    client.close()

if __name__ == "__main__":
    main()