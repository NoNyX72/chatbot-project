import re

RULES = [
    (re.compile(r"привет|здравствуй", re.IGNORECASE), "Здравствуйте! Я бот поддержки."),
    (re.compile(r"доставк|курьер", re.IGNORECASE), "Доставка занимает 1-2 дня."),
    (re.compile(r"возврат|обмен", re.IGNORECASE), "Возврат возможен в течение 14 дней."),
    (re.compile(r"оплат|оплатить|цена|стоимость", re.IGNORECASE), "Оплата возможна картой или наличными при получении."),
]

def get_bot_response(text: str) -> str:
    for pattern, response in RULES:
        if pattern.search(text):
            return response
    return "Извините, я не понял вопрос."