import mysql.connector

def get_db_connection():
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Boomi@2006",  # leave empty if no password
        database="college_chatbot"
    )
    return connection
