from src.loader import load_documents
from src.cleaner import clean_text
from src.chunker import chunk_document

def main():
    documents = load_documents("knowledge_base")
    all_chunks = []

    for doc in documents:
        doc["text"] = clean_text(doc["text"])
        chunks = chunk_document(doc)
        all_chunks.extend(chunks)
        longest = max(len(chunk["text"]) for chunk in chunks)
        print(
            "Имя: ", doc["name"],
            "| символов: ", len(doc["text"]),
            "| чанков: ", len(chunks),
            "| самый длинный: ", longest
        )

    print("Всего чанков:", len(all_chunks))

    for chunk in all_chunks[:3]:
        print("-----")
        print(chunk["document_id"], "|", chunk["source_name"], "|", chunk["chunk_id"])
        print(chunk["text"])

if __name__ == "__main__":
    main()