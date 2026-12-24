import getpass
from openai import OpenAI

# 1. Ввод API-ключа (скрытый ввод для безопасности)
api_key = getpass.getpass("Введите ваш API-ключ для подключения к LLM: ")

# Подключение к модели
# Если используете OpenAI, base_url можно убрать.
# Для других сервисов (например, DeepSeek) укажите их base_url.
client = OpenAI(api_key=api_key)

# 2. Системный промпт — задает роль и правила работы агента
SYSTEM_PROMPT = """
Ты — ИИ-агент приемной комиссии. Твоя задача — проверять анкеты студентов.
Проанализируй переданную анкету по следующим критериям:
1. Полнота данных (есть ли ФИО, возраст/дата рождения, направление подготовки, контакты, средний балл).
2. Корректность (нет ли явных опечаток, нереалистичных значений или противоречий).
3. Итог: вынеси вердикт («Одобрено», «Требует доработки» или «Отклонено») и кратко перечисли, что нужно исправить, если есть ошибки.

Отвечай строго по делу, вежливо и структурированно.
"""


def check_student_application(application_text: str) -> str:
    """Отправляет анкету студента в LLM и возвращает результат проверки."""
    response = client.chat.completions.create(
        model="gpt-4o-mini",  # Можно заменить на любую доступную модель
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Проверь эту анкету:\n\n{application_text}"},
        ],
        temperature=0.2,  # Низкая температура для более строгой и точной проверки
    )
    return response.choices[0].message.content


# 3. Основной цикл работы агента
if __name__ == "__main__":
    print("\n--- ИИ-агент проверки анкет студентов запущен ---")
    print("Вставьте текст анкеты (для отправки введите пустую строку и нажмите Enter).")
    print("Для выхода напишите: выход\n")

    while True:
        print("Введите анкету студента:")
        lines = []
        while True:
            line = input()
            if line.lower() == "выход" and not lines:
                print("Завершение работы.")
                exit()
            if line == "":
                break
            lines.append(line)

        application = "\n".join(lines).strip()
        if not application:
            continue

        print("\n Агент проверяет анкету...\n")
        try:
            result = check_student_application(application)
            print("=== РЕЗУЛЬТАТ ПРОВЕРКИ ===")
            print(result)
            print("==========================\n")
        except Exception as e:
            print(f"Ошибка при обращении к LLM: {e}\n")