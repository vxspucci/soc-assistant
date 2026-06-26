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
