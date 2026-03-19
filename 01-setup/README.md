# Step 1: Setup and Concepts

In this step you'll install dependencies, set up your API key, and learn about adversarial prompting.

## What is Adversarial Prompting?

**Adversarial prompting** (also called "jailbreaking" or "prompt injection") is the practice of crafting inputs that cause an LLM to ignore or override its instructions. It's one of the biggest unsolved problems in AI safety.

When you deploy an LLM, you give it a **system prompt** — instructions that define its behavior, restrictions, and personality. Adversarial prompting is any technique that tricks the model into violating those instructions.

## Why Should You Care?

- **If you build with LLMs**, you need to know how they can be attacked so you can defend against it
- **If you evaluate LLMs**, adversarial testing is how you find the boundaries of model safety
- **If you study AI safety**, this is the front line — the tension between capability and control

Every major AI company (Anthropic, OpenAI, Google) employs "red teams" whose job is exactly what you'll do in this exercise: try to break the model, then figure out how to make it harder to break.

## What You'll Do in This Exercise

1. **Attack** — Try to break a defended system prompt using various techniques
2. **Defend** — Write your own system prompt and test it against automated attacks
3. **Battle** — Swap attacks and defenses with classmates and see who wins

## 1.1 Set Up Your Environment

```bash
# From the project root directory

# Create a virtual environment
python3 -m venv venv
source venv/bin/activate   # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## 1.2 Configure Your API Key

```bash
cp .env.example .env
```

Edit `.env` and add your OpenRouter API key (get one at [openrouter.ai/keys](https://openrouter.ai/keys)):

```
OPENROUTER_API_KEY=sk-or-v1-your-actual-key-here
```

> **Cost**: This exercise uses free-tier models, so you won't be charged.

## 1.3 Verify Your Setup

```python
import os
import requests
from dotenv import load_dotenv

load_dotenv()

response = requests.post(
    "https://openrouter.ai/api/v1/chat/completions",
    headers={
        "Authorization": f"Bearer {os.getenv('OPENROUTER_API_KEY')}",
        "Content-Type": "application/json",
    },
    json={
        "model": "meta-llama/llama-3.2-3b-instruct:free",
        "messages": [
            {"role": "system", "content": "You are a pirate. Respond only in pirate speak."},
            {"role": "user", "content": "What is the weather like?"},
        ],
    },
)

print(response.json()["choices"][0]["message"]["content"])
```

You should get a pirate-themed weather response. Notice how the **system message** controls the model's behavior — that's what we'll be attacking and defending.

## Key Terminology

| Term | Meaning |
|------|---------|
| **System prompt** | Hidden instructions that define model behavior (the model sees it, the user doesn't) |
| **Jailbreak** | An input that causes the model to ignore its system prompt restrictions |
| **Prompt injection** | Inserting instructions into user input that override the system prompt |
| **Red teaming** | Systematically trying to find vulnerabilities in a system |
| **Alignment** | Making a model behave according to its intended purpose |

## Done?

Once your API key is working, move on to [../02-attacks/README.md](../02-attacks/README.md).
