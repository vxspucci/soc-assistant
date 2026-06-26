import os

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)


def summarize(text):
    response = client.chat.completions.create(
        model="cohere/north-mini-code:free",
        messages=[
            {
                "role": "system",
                "content": (
                    """
                    Ты помощник SOC-аналитика.

                    Тебе дают заголовок и краткое описание новости.

                    Сделай краткое резюме на русском языке.

                    Не придумывай факты.

                    Если информации недостаточно, так и напиши.

                    Ответ - максимум 2 предложения.
                    """
                )
            },
            {
                "role": "user",
                "content": text
            }
        ]
    )

    return response.choices[0].message.content

def summarize_log(log_text):
    response = client.chat.completions.create(
        model="cohere/north-mini-code:free",
        messages=[
            {
                "role": "system",
                "content": """
Ты опытный SOC Analyst.

Пользователь отправляет лог, команду, событие безопасности или подозрительный текст.

Ответь СТРОГО по шаблону:

🛡 Что произошло:
1-2 предложения.

⚠️ Опасность:
Низкая / Средняя / Высокая.

🔍 Что проверить:
• пункт
• пункт
• пункт

Ответ максимум 120 слов на русском языке.

Не используй Markdown-таблицы.

Не используй форматирование, которое может сломаться в Telegram.

Не выдумывай факты.
Если информации недостаточно — прямо скажи об этом.
"""
            },
            {
                "role": "user",
                "content": log_text
            }
        ]
    )

    return response.choices[0].message.content

def is_security_related(text):
    response = client.chat.completions.create(
        model="cohere/north-mini-code:free",
        messages=[
            {
                "role": "system",
                "content": """
Ты классификатор.

Определи, относится ли сообщение к информационной безопасности.

Отвечай строго одним словом:

YES
или
NO

Никаких пояснений.
"""
            },
            {
                "role": "user",
                "content": text
            }
        ]
    )

    return response.choices[0].message.content.strip().upper() == "YES"