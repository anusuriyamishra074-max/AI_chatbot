from flask import Flask, render_template_string, request
import sqlite3
import nltk
from nltk.tokenize import word_tokenize

nltk.download("punkt", quiet=True)
nltk.download("punkt_tab", quiet=True)

app = Flask(__name__)

# Database setup
def create_database():
    conn = sqlite3.connect("chat_history.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS chats (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT,
            user_message TEXT,
            bot_response TEXT
        )
    """)

    conn.commit()
    conn.close()

create_database()

# Chatbot response function
def get_response(message):
    words = word_tokenize(message.lower())

    if "hello" in words or "hi" in words:
        return "Hello! How can I help you?"

    elif "how are you" in message.lower():
        return "I am fine! Thank you for asking."

    elif "name" in words:
        return "I am an AI Powered Chatbot."

    elif "help" in words:
        return "Sure! Please tell me your problem."

    elif "course" in words or "courses" in words:
        return "We offer Python, Java and Web Development courses."

    elif "fee" in words or "fees" in words:
        return "Please contact our support team for fee details."

    elif "timing" in words or "time" in words:
        return "Our support hours are 9 AM to 5 PM."

    elif "contact" in words:
        return "You can contact our support team through email."

    elif "admission" in words:
        return "Admissions are currently open."

    elif "thank" in words or "thanks" in words:
        return "You're welcome!"

    else:
        return "Sorry, I don't understand. Please try another question."

# Web page
HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>AI Powered Chatbot</title>
    <style>
        body {
            font-family: Arial;
            background: #eef2f7;
            text-align: center;
            padding: 30px;
        }
        .container {
            background: white;
            max-width: 600px;
            margin: auto;
            padding: 25px;
            border-radius: 12px;
            box-shadow: 0 3px 12px #bbb;
        }
        .chat {
            text-align: left;
            background: #f5f5f5;
            padding: 15px;
            min-height: 180px;
            border-radius: 8px;
            margin-bottom: 15px;
        }
        input {
            padding: 12px;
            width: 65%;
            border: 1px solid #ccc;
            border-radius: 5px;
        }
        button {
            padding: 12px 20px;
            background: #2563eb;
            color: white;
            border: none;
            border-radius: 5px;
            cursor: pointer;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>AI Powered Chatbot</h1>
        <p>Ask me anything!</p>

        <div class="chat">
            {% for item in history %}
                <p><b>You:</b> {{ item[0] }}</p>
                <p><b>Bot:</b> {{ item[1] }}</p>
            {% endfor %}
        </div>

        <form method="POST">
            <input type="text" name="message"
                   placeholder="Type your message..." required>
            <button type="submit">Send</button>
        </form>
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    history = []

    if request.method == "POST":
        message = request.form.get("message", "").strip()

        if message:
            response = get_response(message)

            conn = sqlite3.connect("chat_history.db")
            cursor = conn.cursor()

            cursor.execute(
                "INSERT INTO chats (username, user_message, bot_response) VALUES (?, ?, ?)",
                ("Guest", message, response)
            )

            conn.commit()
            conn.close()

            history.append((message, response))

    return render_template_string(HTML, history=history)

if __name__ == "__main__":
    app.run(debug=True)