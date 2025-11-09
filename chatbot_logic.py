import random
import json
import joblib
from db_connection import get_db_connection
model = joblib.load("college_chatbot_model.pkl")
def get_response(user_message):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    # Fetch all intents
    cursor.execute("SELECT patterns, responses FROM intents")
    intents = cursor.fetchall()

    cursor.close()
    conn.close()

    for intent in intents:
        patterns = json.loads(intent['patterns'])
        for pattern in patterns:
            if pattern.lower() in user_message.lower():
                responses = json.loads(intent['responses'])
                return random.choice(responses)

    return "I'm not sure about that. You can ask about SECE admissions, departments, or placements!"
