import nltk
import sqlite3
from nltk.tokenize import word_tokenize

# Download required NLTK data
nltk.download('punkt', quiet=True)
nltk.download('punkt_tab', quiet=True)

# Connect to SQLite database
conn = sqlite3.connect("chat_history.db")
cursor = conn.cursor()

# Create chat history table
cursor.execute("""
CREATE TABLE IF NOT EXISTS chats (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    user_message TEXT,
    bot_response TEXT
)
""")
conn.commit()

print("====================================")
print("          AI POWERED CHATBOT")
print("====================================")

name = input("Bot: What is your name? ")
print("Bot: Nice to meet you,", name)

print("\nBot: How can I help you?")
print("Bot: Type 'bye' to exit.")

while True:
    user = input("\nYou: ").lower()
    words = word_tokenize(user)

    if user == "bye":
        response = "Goodbye " + name + "! Have a nice day."
        print("Bot:", response)

        cursor.execute(
            "INSERT INTO chats (username, user_message, bot_response) VALUES (?, ?, ?)",
            (name, user, response)
        )
        conn.commit()
        break

    elif "hello" in words or "hi" in words:
        response = "Hello " + name + "! How can I help you?"

    elif "how are you" in user:
        response = "I am fine! What about you?"

    elif "your name" in user:
        response = "I am your AI Powered Chatbot."

    elif "help" in words:
        response = "Sure! Please tell me your problem."

    elif "course" in words or "courses" in words:
        response = "We offer Python, Java and Web Development courses."

    elif "fee" in words or "fees" in words:
        response = "Please contact our support team for fee details."

    elif "timing" in words or "time" in words:
        response = "Our support hours are 9 AM to 5 PM."

    elif "contact" in words:
        response = "You can contact our support team through email."

    elif "admission" in words:
        response = "Admissions are currently open."

    elif "thank" in words or "thanks" in words:
        response = "You're welcome!"

    else:
        response = "Sorry, I don't understand. Please try another question."

    print("Bot:", response)

    # Save conversation in database
    cursor.execute(
        "INSERT INTO chats (username, user_message, bot_response) VALUES (?, ?, ?)",
        (name, user, response)
    )
    conn.commit()

conn.close()