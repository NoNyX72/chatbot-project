Чат-бот поддержки

Итоговый проект по дисциплинам "Разработка программных модулей" (бэкенд) и "JavaScript" (фронтенд).

Описание
Веб-приложение на FastAPI. Пользователь регистрируется, входит и общается с ботом. Бот отвечает по ключевым словам (доставка, возврат, оплата). История сохраняется в базе данных.

Стек технологий
Бэкенд: Python, FastAPI, SQLAlchemy (SQLite), Pydantic, JWT, Pwdlib.
Фронтенд: HTML5, CSS3, JavaScript (fetch, async/await, localStorage).

Установка и запуск (Бэкенд)

1. Создайте виртуальное окружение и активируйте его:
   ```bash
   python -m venv venv
   venv/Scripts/activate

2. Установите зависимости:

bash
pip install -r requirements.txt

3. Запустите сервер:

bash
uvicorn app.main:app --reload

4. Откройте документацию API (Swagger UI):
http://127.0.0.1:8000/docs

