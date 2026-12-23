from src.loader import load_documents
from src.cleaner import clean_text


def main():
    documents = load_documents("knowledge_base")

    for doc in documents:
        default = len(doc["text"])
        doc["text"] = clean_text(doc["text"])
        cleaned = len(doc["text"])
        print(doc["name"], default, "-->", cleaned)

    print("Загружено документов:", len(documents))


if __name__ == "__main__":
    main()