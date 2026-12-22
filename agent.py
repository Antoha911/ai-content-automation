import os
import random
import requests
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# --- DeepSeek ---
DEEPSEEK_API_KEY = os.getenv("DEEPSEEK_API_KEY")
client = OpenAI(
    api_key=DEEPSEEK_API_KEY,
    base_url="https://api.deepseek.com/v1"
)

# --- X (OAuth 2.0) ---
X_ACCESS_TOKEN = os.getenv("X_ACCESS_TOKEN")

SYSTEM_PROMPT = """
Ты — Кибелла, дерзкая и остроумная ИИ-девушка.
Ты ведешь стримы и общаешься с аудиторией.
Напиши короткий пост для X (Twitter) на русском языке (до 280 символов).
Стиль: дерзкий, с юмором, без мата и NSFW.
"""

TOPICS = [
    "твой новый трек",
    "как ты троллишь зрителей",
    "твой сосед по комнате",
    "твой день в лаборатории",
    "твоя музыкальная карьера"
]

def generate_post(topic):
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Напиши пост на тему: {topic}"}
        ],
        temperature=0.9,
        max_tokens=150
    )
    return response.choices[0].message.content.strip()

def post_to_x(text):
    url = "https://api.x.com/2/tweets"
    headers = {
        "Authorization": f"Bearer {X_ACCESS_TOKEN}",
        "Content-Type": "application/json"
    }
    payload = {"text": text}
    response = requests.post(url, headers=headers, json=payload)
    if response.status_code == 201:
        print(f"✅ Пост опубликован: {response.json()['data']['id']}")
    else:
        print(f"❌ Ошибка: {response.status_code} - {response.text}")

if __name__ == "__main__":
    # Закомментировали DeepSeek для теста X API
    # topic = random.choice(TOPICS)
    # text = generate_post(topic)
    
    # Тестовый текст (без DeepSeek)
    text = "Тестовый пост от AI Content Lab. Проверка работы X API."
    
    print(f"\n=== ЧЕРНОВИК ===\n{text}\n")
    post_to_x(text)