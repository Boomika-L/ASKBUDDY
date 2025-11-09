import mysql.connector
import json

# 1️⃣ Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Boomi@2006",  # your actual password
    database="college_chatbot"
)
cursor = conn.cursor()

# 2️⃣ Create table if not exists (safety)
cursor.execute("""
    CREATE TABLE IF NOT EXISTS intents (
        id INT AUTO_INCREMENT PRIMARY KEY,
        tag VARCHAR(100),
        patterns JSON NOT NULL,
        responses JSON NOT NULL
    )
""")

# 3️⃣ Load intents.json
with open("intents.json", "r", encoding="utf-8") as file:
    data = json.load(file)

# 4️⃣ Insert each intent into MySQL
for intent in data["intents"]:
    tag = intent["tag"]
    patterns = json.dumps(intent["patterns"])
    responses = json.dumps(intent["responses"])

    cursor.execute(
        "INSERT INTO intents (tag, patterns, responses) VALUES (%s, %s, %s)",
        (tag, patterns, responses)
    )

# 5️⃣ Commit & Close
conn.commit()
conn.close()

print("✅ All intents inserted successfully from intents.json!")
