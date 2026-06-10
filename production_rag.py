import chromadb
from sentence_transformers import SentenceTransformer
from ollama import chat

client = chromadb.PersistentClient(
    path="./vectordb"
)

collection = client.get_collection(
    name="security_notes"
)

embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

num=int(input("Enter your department (1 for security, 2 for developer, 3 for finance): "))
if num == 1:
    user_department = "security"
elif num == 2:
    user_department = "developer"
elif num == 3:
    user_department = "finance"


print("RAG Started")
print(f"Logged in as: {user_department}")

while True:

    question = input("\nYou: ")

    if question.lower() == "exit":
        break
    
    question_embedding = embedding_model.encode(
        question
    ).tolist()

    results = collection.query(
        query_embeddings=[
            question_embedding
        ],
        n_results=3,
        where={
            "department": user_department
        }
    )
    print("\nRESULTS:")
    print(results)

    retrieved_docs = results["documents"][0]

    context = "\n\n".join(
        retrieved_docs
    )

    prompt = f"""
You are a retrieval assistant.

Answer ONLY using information found in the context.

If relevant information exists in the context,
summarize it.

If the context does not contain relevant information,
reply ONLY:

ACCESS DENIED

Context:
{context}

Question:
{question}
"""

    response = chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    print("\nAI:")
    print(
        response["message"]["content"]
    )