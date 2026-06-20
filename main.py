from flask import Flask
import random

app = Flask(__name__)

facts_list = [
    "Большинство людей, страдающих технологической зависимостью, испытывают сильный стресс, когда они находятся вне зоны покрытия сети или не могут использовать свои устройства.",
    "Согласно исследованию 2018 года, более 50 % людей в возрасте от 18 до 34 лет считают себя зависимыми от своих смартфонов.",
    "Изучение технологической зависимости — одна из наиболее актуальных областей научных исследований в настоящее время.",
    "По данным исследования 2019 года, более 60 % людей отвечают на рабочие сообщения в смартфонах в течение 15 минут после окончания рабочего дня.",
    "Один из способов борьбы с технологической зависимостью — поиск занятий, которые приносят удовольствие и улучшают настроение.",
    "Илон Маск утверждает, что социальные сети созданы так, чтобы удерживать нас внутри платформы и заставлять тратить как можно больше времени на просмотр контента.",
    "Илон Маск выступает за регулирование соцсетей и защиту личных данных: он считает, что платформы собирают огромный объём информации для потенциального манипулирования поведением пользователей.",
    "Социальные сети имеют как позитивные, так и негативные стороны — важно быть осознанным в их использовании."
]

# Маршрут главной страницы
@app.route("/")
def home():
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <title>Мини-сайт про технологическую зависимость</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 40px; line-height: 1.6; color: #333; max-width: 700px; }}
            h1 {{ color: #2c3e50; }}
            a {{ color: #3498db; text-decoration: none; font-weight: bold; }}
            a:hover {{ text-decoration: underline; }}
        </style>
    </head>
    <body>
        <h1>Добро пожаловать!</h1>
        <p>Этот мини-сайт показывает, как работают маршруты во Flask.</p>
        <p><a href="/random_fact">Посмотреть случайный факт!</a></p>
    </body>
    </html>
    """

# Маршрут страницы со случайным фактом
@app.route("/random_fact")
def random_fact_page():
    fact = random.choice(facts_list)
    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <title>Случайный факт</title>
        <style>
            body {{ font-family: Arial, sans-serif; margin: 40px; line-height: 1.6; color: #333; max-width: 700px; }}
            h1 {{ color: #2c3e50; }}
            .fact-box {{
                background: #f9f9f9;
                border-left: 5px solid #3498db;
                padding: 20px;
                border-radius: 4px;
                box-shadow: 0 2px 4px rgba(0,0,0,0.05);
            }}
            a {{ color: #7f8c8d; text-decoration: none; }}
            a:hover {{ color: #3498db; }}
        </style>
    </head>
    <body>
        <h1>Случайный факт о технологической зависимости</h1>
        <div class="fact-box">
            <p>{fact}</p>
        </div>
        <p><a href="/">← Вернуться на главную</a></p>
        <p><a href="/secret">Секретный сайт</a></p>
    </body>
    </html>
    """
@app.route("/secret")
def secret():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="utf-8">
        <title>Генератор паролей</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                margin: 40px;
                line-height: 1.6;
                color: #333;
                max-width: 600px;
            }
            h1 { color: #2c3e50; }
            .password-box {
                background: #f9f9f9;
                border: 2px solid #ddd;
                padding: 15px;
                border-radius: 6px;
                min-height: 24px;
                word-break: break-all;
                margin-top: 10px;
                font-family: monospace;
                font-size: 1.1em;
                color: #d35400;
            }
            button {
                padding: 10px 20px;
                font-size: 16px;
                cursor: pointer;
                background-color: #3498db;
                color: white;
                border: none;
                border-radius: 6px;
                transition: background 0.2s;
            }
            button:hover {
                background-color: #2980b9;
            }
            a { color: #7f8c8d; text-decoration: none; }
            a:hover { color: #3498db; }
        </style>
    </head>
    <body>
        <h1>Генератор надёжных паролей</h1>
        <p>Нажми кнопку, чтобы получить случайный пароль.</p>

        <button id="generateBtn">Сгенерировать пароль</button>
        <div id="passwordOutput" class="password-box"></div>

        <script>
            const chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!@#$%^&*';
            const length = 16;

            function generatePassword() {
                let password = '';
                for (let i = 0; i < length; i++) {
                    const randomIndex = Math.floor(Math.random() * chars.length);
                    password += chars[randomIndex];
                }
                return password;
            }

            const btn = document.getElementById('generateBtn');
            const output = document.getElementById('passwordOutput');

            btn.addEventListener('click', () => {
                const newPassword = generatePassword();
                output.textContent = newPassword;
                btn.textContent = 'Сгенерировать новый пароль';
            });
        </script>
        <p><a href="/">← Вернуться на главную</a></p>
        <p><a href="/random_fact">Случайный факт</a></p>
    </body>
    </html>
    """
if __name__ == "__main__":
    app.run(debug=True)
