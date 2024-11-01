import openai
import json
import time

def parse_field_report(raw_text: str, max_retries=3) -> dict:
    prompt = f"Extract the crop type, soil pH, and moisture level from this text. Return strictly as JSON.\nText: {raw_text}"
    
    for attempt in range(max_retries):
        try:
            response = openai.ChatCompletion.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.1
            )
            content = response.choices[0].message['content']
            return json.loads(content) # Fails if the model hallucinates text outside JSON
        except (json.JSONDecodeError, openai.error.OpenAIError) as e:
            if attempt == max_retries - 1:
                raise e
            time.sleep(2 ** attempt)