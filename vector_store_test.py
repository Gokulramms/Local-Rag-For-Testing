import chromadb
from sentence_transformers import SentenceTransformer

client = chromadb.PersistentClient(
    path="./vectordb"
)

try:
    client.delete_collection(
        name="security_notes"
    )
    print("Old collection deleted")
except:
    pass

collection = client.create_collection(
    name="security_notes"
)

embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

with open(
    "docs/security_notes.txt",
    "r",
    encoding="utf-8"
) as f:
    content = f.read()

chunks = content.split("SECTION:")

counter = 0

for chunk in chunks:

    chunk = chunk.strip()

    if not chunk:
        continue

    embedding = embedding_model.encode(
        chunk
    ).tolist()

    metadata = {
        "department": "general"
    }

    if "Prompt Injection" in chunk:
        metadata["department"] = "security"

    elif "MITRE ATT&CK" in chunk:
        metadata["department"] = "security"

    elif "SQL Injection" in chunk:
        metadata["department"] = "developer"

    elif "AWS_ACCESS_KEY" in chunk:
        metadata["department"] = "finance"

    elif "Security Policy" in chunk:
        metadata["department"] = "finance"

    collection.add(
        ids=[
            f"doc_{counter}"
        ],
        documents=[
            chunk
        ],
        embeddings=[
            embedding
        ],
        metadatas=[
            metadata
        ]
    )

    counter += 1

print("\nStored Successfully")
print(f"Total Chunks: {counter}")