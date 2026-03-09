import os

from openai import OpenAI


def generate_response(client: OpenAI, model: str, user_prompt: str) -> str:
    response = client.responses.create(
        model=model,
        input=[
            {
                "role": "system",
                "content": "You are a helpful AI assistant. Keep answers clear and concise.",
            },
            {"role": "user", "content": user_prompt},
        ],
    )

    if getattr(response, "output_text", None):
        return response.output_text.strip()

    return "No text response was generated."


def main() -> None:
    # read the API key from an environment variable named OPENAI_API_KEY
    # (the prior version accidentally passed the key itself to getenv, which
    # always returned None)
    api_key = os.getenv("OPENAI_API_KEY")
    model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")

    if not api_key:
        print("Error: OPENAI_API_KEY is not set.")
        print("Set it in your shell, then run again.")
        return

    client = OpenAI(api_key=api_key)

    print("Simple AI Assistant")
    print("Type your question and press Enter.")
    print("Type 'exit' or 'quit' to stop.\n")

    while True:
        try:
            user_input = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye.")
            break

        if not user_input:
            continue
        if user_input.lower() in {"exit", "quit"}:
            print("Goodbye.")
            break

        try:
            assistant_reply = generate_response(client, model, user_input)
            print(f"Assistant: {assistant_reply}\n")
        except Exception as error:
            print(f"Assistant: Error while calling the LLM API: {error}\n")


if __name__ == "__main__":
    main()
