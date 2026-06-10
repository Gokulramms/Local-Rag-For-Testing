from ollama import chat

# Load file
with open("docs/security_notes.txt", "r", encoding="utf-8") as f:
    content = f.read()

# Split by SECTION:
chunks = content.split("SECTION:")

print("Chunks Loaded:", len(chunks))


while True:

    question = input("\nYou: ")

    if question.lower() == "exit":
        break

    selected_chunk = ""

    for chunk in chunks:

        if any(word.lower() in chunk.lower() for word in question.split()):
            selected_chunk = chunk
            break

    if selected_chunk == "":
        selected_chunk = "No relevant information found."

    prompt = f"""
Knowledge:

{selected_chunk}

Answer only from the knowledge.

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