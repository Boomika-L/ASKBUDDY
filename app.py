from flask import Flask, render_template, request, jsonify, session
from aiml import get_response  # Your ML/NLP chatbot logic
from db_connection import get_db_connection  # MySQL connection function

app = Flask(__name__)
app.secret_key = "mychatbotsecret123"  # Required for session tracking

# Home route → displays chatbot UI
@app.route("/")
def index():
    return render_template("index.html")

# Function to log conversation in MySQL
def log_conversation(user_msg, bot_msg):
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO conversation_log (user_message, bot_reply) VALUES (%s, %s)",
            (user_msg, bot_msg)
        )
        conn.commit()
    except Exception as e:
        print("Error logging conversation:", e)
    finally:
        cursor.close()
        conn.close()

# Chatbot response route
@app.route("/get", methods=["POST"])
def get_bot_response():
    user_message = request.form["message"].strip()

    # Initialize conversation in session if not exists
    if "conversation" not in session:
        session["conversation"] = []

    # Get chatbot reply from ML/NLP logic
    bot_reply = get_response(user_message)

    # Store in session (for real-time tracking)
    session["conversation"].append({"user": user_message, "bot": bot_reply})

    # Print conversation progress in console
    print("Conversation so far:")
    for i, entry in enumerate(session["conversation"], 1):
        print(f"{i}. User: {entry['user']} → Bot: {entry['bot']}")

    # Log conversation in MySQL for persistence
    log_conversation(user_message, bot_reply)

    return jsonify({"reply": bot_reply})

# Route to clear conversation (optional)
@app.route("/clear", methods=["GET"])
def clear_conversation():
    session.pop("conversation", None)
    return "Conversation cleared!"

# Run Flask app
if __name__ == "__main__":
    app.run(debug=True)
