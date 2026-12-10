from config import get_openrouter_api_key
from openai import OpenAI
import time

client = OpenAI(
    base_url='https://openrouter.ai/api/v1',
    api_key=get_openrouter_api_key()
)

def get_completion(prompt: str, system: str, model: str) -> str:
    start_time = time.time()
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt},
                  {"role": "system", "content": system}],
        max_tokens=600,
        temperature=0.7
    )
    end_time = time.time() 
    print(f"Model: {model}, Time taken: {end_time - start_time:.2f} seconds")
    return response.choices[0].message.content