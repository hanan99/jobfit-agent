import time

from openai import OpenAI

from jobfit import config

client = OpenAI(base_url=config.LLM_BASE_URL, api_key=config.LLM_API_KEY)


def chat(messages: list[dict], temperature: float = 0.0) -> str:
    """Send messages to the configured LLM and return the reply text."""
    response = client.chat.completions.create(
        model=config.LLM_MODEL,
        messages=messages,
        temperature=temperature,
    )
    return response.choices[0].message.content


if __name__ == "__main__":
    start = time.perf_counter()
    reply = chat([{"role": "user", "content": "Say hi in 3 words"}])
    print(f"[{config.LLM_MODEL}] {reply}  ({time.perf_counter() - start:.1f}s)")
