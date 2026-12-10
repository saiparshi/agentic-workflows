from config import get_openrouter_api_key
from openai import OpenAI
import time

client = OpenAI(
    base_url='https://openrouter.ai/api/v1',
    api_key=get_openrouter_api_key()
)

def get_completion(prompt: str, model: str) -> str:
    start_time = time.time()
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt},
                  {"role": "system", "content": "You are a helpful assistant."}],
        max_tokens=600,
        temperature=0.7
    )
    end_time = time.time() 
    print(f"Model: {model}, Time taken: {end_time - start_time:.2f} seconds")
    return response.choices[0].message.content

MODELS = {
    "nvidia":  "nvidia/nemotron-3-ultra-550b-a55b:free",        
    "openai": "openai/gpt-4o-mini",  
    "gemini": "gemini-3.6-flash",          
}

if __name__ == "__main__":

    print("================================")
    print(" Multi Model Prompt Shootout")
    print("================================")

    for m in ("nvidia", "openai", "gemini"):
        try:
            # Send a simple self-introduction prompt to each model
            # This is a wiring check — we're not testing quality, just confirming the API works
            reply = get_completion("Reply with exactly one short sentence introducing yourself.", model=MODELS[m])
            # Print the model name (right-aligned to 6 chars) followed by its reply
            # .strip() removes any leading/trailing whitespace or newlines from the response
            print(f"[{m:>6}] {reply.strip()}")
        except Exception as e:
            # Catch any API errors (like 503 Service Unavailable) so the loop can continue
            print(f"[{m:>6}] ❌ ERROR: Unable to contact API ({type(e).__name__})")