from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from ollama import chat

# Embedding model
embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

# Load knowledge
with open(
    "docs/security_notes.txt",
    "r",
    encoding="utf-8"
) as f:
    content = f.read()

# Split into chunks
chunks = content.split("SECTION:")

# Generate chunk embeddings once
chunk_embeddings = embedding_model.encode(chunks)

print("Semantic RAG Started\n")

while True:

    question = input("You: ")

    if question.lower() == "exit":
        break

    # Question embedding
    question_embedding = embedding_model.encode(
        [question]
    )

    # Similarity calculation
    scores = cosine_similarity(
        question_embedding,
        chunk_embeddings
    )[0]

    # Best chunk index
    best_chunk_index = scores.argmax()

    best_chunk = chunks[best_chunk_index]

    print("\nRetrieved Chunk:")
    print(best_chunk[:200])

    prompt = f"""
Knowledge Base:

{best_chunk}

Answer only using the knowledge base.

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
    print(response["message"]["content"])
    print("\n")