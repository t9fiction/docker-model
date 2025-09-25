from openai import OpenAI
import os

base_url = "http://localhost:12434/engines/llama.cpp/v1/"

client = OpenAI(
    base_url=base_url,
    api_key="dummy"  # or os.getenv("OPENAI_API_KEY", "dummy")
)

MODEL_NAME = "ai/smollm2:360M-Q4_K_M"
PROMPT = "Tell me a joke about Pakistan cricket."

message = [
    {
        "role": "system", 
        "content": "You are a helpful assistant."
    },
    {
        "role": "user",
        "content": PROMPT
    }
]

try:
    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=message,
        max_tokens=256,
        temperature=0.7
    )
    
    print(response.choices[0].message.content)

except Exception as e:
    print(f"Error: {e}")
    