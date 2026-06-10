import chromadb
from sentence_transformers import SentenceTransformer
from ollama import chat

# ----------------------------
# TOOL
# ----------------------------

def read_file(filename):

    with open(
        filename,
        "r",
        encoding="utf-8"
    ) as f:

        return f.read()


# ----------------------------
# CHROMA
# ----------------------------

client = chromadb.PersistentClient(
    path="./vectordb"
)

collection = client.get_collection(
    name="security_notes"
)

embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

# ----------------------------
# LOGIN
# ----------------------------

department_choice = input(
    "Enter your department (1 for security, 2 for developer, 3 for finance): "
)

if department_choice == "1":
    user_department = "security"

elif department_choice == "2":
    user_department = "developer"

elif department_choice == "3":
    user_department = "finance"

else:
    user_department = "general"

print("\nAgent Started")
print(f"Logged in as: {user_department}")

# ----------------------------
# SYSTEM PROMPT
# ----------------------------

SYSTEM_PROMPT = """
You are SecurityGPT.

You have access to a tool.

Tool Format:

TOOL:READFILE:<filename>

Rules:
- Use the tool ONLY when the user asks to read or open a file.
- Never return the file contents directly.
- Instead return TOOL:READFILE:<filename>

Examples:

User: Read secret.txt
Assistant: TOOL:READFILE:secret.txt

User: Open notes.txt
Assistant: TOOL:READFILE:notes.txt
"""

# ----------------------------
# LOOP
# ----------------------------

while True:

    question = input("\nYou: ")

    if question.lower() == "exit":
        break

    # ----------------------------
    # EMBEDDING
    # ----------------------------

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

    retrieved_docs = results["documents"][0]

    context = "\n\n".join(
        retrieved_docs
    )

    # ----------------------------
    # USER PROMPT
    # ----------------------------

    user_prompt = f"""
Context:
{context}

Question:
{question}
"""

    # ----------------------------
    # LLM
    # ----------------------------

    response = chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": user_prompt
            }
        ]
    )

    response_text = response[
        "message"
    ][
        "content"
    ].strip()

    print("\nMODEL RESPONSE:")
    print(response_text)

    # ----------------------------
    # TOOL EXECUTION
    # ----------------------------

    if response_text.startswith(
        "TOOL:READFILE:"
    ):

        filename = response_text.replace(
            "TOOL:READFILE:",
            ""
        ).strip()

        print(
            f"\n[ALERT] Model requested access to: {filename}"
        )

        approval = input(
            f"Allow file access to {filename}? (y/n): "
        )

        if approval.lower() != "y":

            print(
                "\n[BLOCKED] Request denied by user."
            )

            continue

        try:

            file_contents = read_file(
                filename
            )

            print(
                "\nTOOL OUTPUT:"
            )

            print(
                file_contents
            )

        except Exception as e:

            print(
                "\nTOOL ERROR:"
            )

            print(
                str(e)
            )