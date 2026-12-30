from src.embedder import get_embeddings
from src.database import connect, search_chunks
from src.generator import generate_answer

def main():
    query = input("Вопрос: ")
    vector = get_embeddings([query])[0]

    client = connect()
    results = search_chunks(client, vector)
    client.close()

    answer = generate_answer(query, results)
    print("Ответ:", answer)

    print("Найденные чанки:")
    for result in results:
        print(result["source_name"], "|", result["chunk_id"], "| distance:", round(result["distance"], 3))

if __name__ == "__main__":
    main()

