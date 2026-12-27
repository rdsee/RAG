from src.embedder import get_embeddings
from src.database import connect, search_chunks

def main():
    query = input("Вопрос: ")
    vector = get_embeddings([query])[0]

    client = connect()
    results = search_chunks(client, vector)
    client.close()

    for result in results:
        print("-----")
        print(result["source_name"], "|", result["chunk_id"], "| distance:", round(result["distance"], 3))
        print(result["text"])

if __name__ == "__main__":
    main()

