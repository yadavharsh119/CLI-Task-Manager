from google import genai
from groq import Groq
from config import GROQ_API_KEY
from config import GEMINI_API_KEY

client = Groq(api_key=GROQ_API_KEY)


def ask_llm(prompt: str) -> str:
    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[{"role": "user", "content": prompt}],
    )
    return response.choices[0].message.content or ""


def text_parser(text: str) -> list[str]:
    prompt = f"Extract the tasks from this text, just give tasks in plain text nothing else :\n{text}"
    reply = ask_llm(prompt)
    tasks = []
    for line in reply.split("\n"):
        if line.strip():
            tasks.append(line.strip())
    return tasks


if __name__ == "__main__":
    print(text_parser("I need to finsh assignment and email companies for internships"))
