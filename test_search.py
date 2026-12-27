from src.embedder import get_embeddings
from src.database import connect, search_chunks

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
        for result in search_chunks(client, vector):
            print("-----")
            print(result["source_name"], "|", result["chunk_id"], "| distance:", round(result["distance"], 3))
            print(result["text"])

    client.close()

if __name__ == "__main__":
    main()