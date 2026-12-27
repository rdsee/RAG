import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(
    api_key=os.getenv("GEMINI_API_KEY"),
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
    max_retries=15,
)

def get_embeddings(texts):
    response = client.embeddings.create(model="gemini-embedding-001", input=texts)
    return [item.embedding for item in response.data]

if __name__ == "__main__":
    vectors = get_embeddings(["Как вернуть деньги?", "Возврат оплаты за курс"])
    print("Векторов:", len(vectors))
    print("Чисел в одном векторе:", len(vectors[0]))
    print("Первые 5 чисел:", vectors[0][:5])