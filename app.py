from ollama import chat

print("AI Security Assistant Started")
print("Type 'exit' to quit\n")

while True:

    question = input("You: ")

    if question.lower() == "exit":
        break

    response = chat(
        model="qwen2.5:3b",
        messages=[
            {
                "role": "user",
                "content": question
            }
        ]
    )

    print("\nAI:")
    print(response["message"]["content"])
    print("\n")