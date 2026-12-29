import os
from openai import OpenAI

client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=os.environ["NVIDIA_API_KEY"],
)

reply = client.chat.completions.create(
    model="nvidia/nemotron-3.5-lightning-30b-a3b",
    messages=[{"role": "user", "content": "Say hello in one sentence."}],
    extra_body={"chat_template_kwargs": {"enable_thinking": False}},
)

print(reply.choices[0].message.content)
