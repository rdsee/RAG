def chunk_text(text, chunk_size=500, overlap=1):
    chunks = []
    current = []
    for line in text.splitlines():
        if current and len("\n".join(current + [line])) > chunk_size:
            chunks.append("\n".join(current))
            current = current[-overlap:]
        current.append(line)
    chunks.append("\n".join(current))
    return chunks

def chunk_document(doc):
    document_id = doc["name"].replace(".txt", "")
    result = []
    for number, text in enumerate(chunk_text(doc["text"]), start=1):
        result.append({
            "document_id": document_id,
            "source_name": doc["name"],
            "chunk_id": f"{document_id}_{number}",
            "text": text,
        })
    return result