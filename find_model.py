"""Test which NVIDIA hosted models this API key can actually use."""
import os
from openai import OpenAI

client = OpenAI(base_url="https://integrate.api.nvidia.com/v1",
                api_key=os.environ["NVIDIA_API_KEY"], timeout=60)

models = [
    "nvidia/nemotron-3.5-lightning-30b-a3b",
    "nvidia/nemotron-3.5-bolt-e4b",
    "qwen/qwen4-35b-a3b",
    "google/gemma-3-4b-it",
    "nvidia/llama-3.1-nemotron-safety-guard-8b-v3",
]

for m in models:
    try:
        r = client.chat.completions.create(
            model=m,
            messages=[{"role": "user", "content": "Say hello in 5 words."}],
            max_tokens=50,
        )
        print("WORKS  ", m, "->", (r.choices[0].message.content or "").strip()[:60])
    except Exception as e:
        print("FAILED ", m, "->", type(e).__name__)
