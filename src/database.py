import weaviate
from weaviate.classes.config import Configure, DataType, Property
from weaviate.classes.data import DataObject
from weaviate.util import generate_uuid5
from weaviate.classes.query import MetadataQuery

COLLECTION_NAME = "Chunk"

def connect():
    return weaviate.connect_to_local(port=8090)

def create_collection(client):
    if client.collections.exists(COLLECTION_NAME):
        return
    client.collections.create(
        name=COLLECTION_NAME,
        vector_config=Configure.Vectors.self_provided(),
        properties=[
            Property(name="document_id", data_type=DataType.TEXT),
            Property(name="source_name", data_type=DataType.TEXT),
            Property(name="chunk_id", data_type=DataType.TEXT),
            Property(name="text", data_type=DataType.TEXT),
        ],
    )


def save_chunks(client, chunks, vectors):
    objects = []
    for chunk, vector in zip(chunks, vectors):
        objects.append(DataObject(
            uuid=generate_uuid5(chunk["chunk_id"]),
            properties=chunk,
            vector=vector,
        ))
    collection = client.collections.get(COLLECTION_NAME)
    result = collection.data.insert_many(objects)
    if result.has_errors:
        raise RuntimeError(result.errors)

def count_chunks(client):
    collection = client.collections.get(COLLECTION_NAME)
    return collection.aggregate.over_all(total_count=True).total_count

def search_chunks(client, vector, top_k=3):
    collection = client.collections.get(COLLECTION_NAME)
    response = collection.query.near_vector(
        near_vector=vector,
        limit=top_k,
        return_metadata=MetadataQuery(distance=True),
    )
    results = []
    for item in response.objects:
        results.append({
            "source_name": item.properties["source_name"],
            "chunk_id": item.properties["chunk_id"],
            "text": item.properties["text"],
            "distance": item.metadata.distance,
        })
    return results



if __name__ == "__main__":
    client = connect()
    create_collection(client)
    print("Коллекции в базе:", list(client.collections.list_all()))
    client.close()

