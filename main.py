from src.loader import load_documents
from src.cleaner import clean_text
from src.chunker import chunk_document
from src.embedder import get_embeddings
from src.database import connect, create_collection, save_chunks, count_chunks

def main():
    documents = load_documents("knowledge_base")
    client = connect()
    create_collection(client)

    for doc in documents:
        doc["text"] = clean_text(doc["text"])
        chunks = chunk_document(doc)
        vectors = get_embeddings([chunk["text"] for chunk in chunks])
        save_chunks(client, chunks, vectors)
        print(doc["name"], "| загружено чанков:", len(chunks))

    print("Всего в базе:", count_chunks(client))
    client.close()

if __name__ == "__main__":
    main()