import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
TOKEN = os.getenv('API_KEY')
print(TOKEN)

client = OpenAI(api_key=TOKEN)

stream = client.chat.completions.create(
    model='gpt-4o-mini',
    messages=[
    {"role": "system", "content": "Вы - поэтический помощник, умеющий объяснять сложные программные концепции с творческим размахом."},
    {"role": "user", "content": "Составьте стихотворение, которое объясняет концепцию рекурсии в программировании."}
  ]
)

print(stream)