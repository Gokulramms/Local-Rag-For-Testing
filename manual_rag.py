# inspect_db.py

import chromadb

client = chromadb.PersistentClient(
    path="./vectordb"
)

collection = client.get_collection(
    name="security_notes"
)

data = collection.get()

print("\nTOTAL DOCS:")
print(len(data["documents"]))

print("\nDOCUMENTS:")

for i, doc in enumerate(data["documents"]):
    print("\n----------------")
    print(i)
    print(doc[:300])