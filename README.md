# Simple AI Assistant using an LLM

This project is a basic AI assistant that:
1. Accepts input from the user
2. Sends the input prompt to an LLM
3. Receives the generated response
4. Displays the response in the terminal

It uses the OpenAI API directly with Python.

## Files

- `assistant.py`: Main application
- `requirements.txt`: Python dependencies

## Prerequisites

- Python 3.9+
- An OpenAI API key

## Setup

```bash
python3 -m venv .venv
source .venn/bin/activate
pip install -r requirements.txt
# make sure to put your key into the environment variable named
# OPENAI_API_KEY (the script reads that name with os.getenv).
export OPENAI_API_KEY="your_api_key_here"
```

Optional: choose a model (default is `gpt-4o-mini`):

```bash
export OPENAI_MODEL="gpt-4o-mini"
```

> **Note:** the example script reads `OPENAI_API_KEY` using
> `os.getenv("OPENAI_API_KEY")`. Passing the literal key string to
> `getenv` (as in an earlier draft) will not work; you must set the
> variable name, not its value, in your shell.


## Run

```bash
python3 assistant.py
```

## Example Interaction

Example input:

```text
Explain what machine learning is in simple terms.
```

Example output:

```text
Machine learning is a way for computers to learn from examples instead of being told every rule. By finding patterns in data, they can make predictions or decisions on new information.
```

Another example:

```text
You: Give me 3 tips to study effectively.
Assistant: 1) Study in short focused blocks (like 25-45 minutes). 2) Practice recall by testing yourself without notes. 3) Review regularly over several days instead of cramming.
```

## Notes

- Responses can vary by model and prompt.
- Type `exit` or `quit` to stop the assistant.
# Assignment-1
# Assignment-1
