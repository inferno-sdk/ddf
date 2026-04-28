import sqlite3

db = sqlite3.connect("messanger.db")
cursor = db.cursor()

def create_tables():
    query = """
    CREATE TABLE IF NOT EXISTS 'users'(
    'id' INTEGER PRIMARY KEY AUTOINCREMENT,
    'username' TEXT NOT NULL UNIQUE,
    'created_at' TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """
    cursor.execute(query)

    query = """
    CREATE TABLE IF NOT EXISTS 'chats'(
    'id' INTEGER PRIMARY KEY AUTOINCREMENT,
    'name' TEXT NOT NULL,
    'created_at' TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
    """
    cursor.execute(query)

    query = """
    CREATE TABLE IF NOT EXISTS 'messages'(
    'id' INTEGER PRIMARY KEY AUTOINCREMENT,
    'text' TEXT NOT NULL,
    'timestamp' TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    'user_id' INTEGER NOT NULL,
    'chat_id' INTEGER NOT NULL
    )
    """
    cursor.execute(query)


    query = """
    CREATE TABLE IF NOT EXISTS 'chat_members'(
    'chat_id' INTEGER NOT NULL,
    'user_id' INTEGER NOT NULL,
    'joined_at' TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY(chat_id, user_id)
    )
    """
    cursor.execute(query)

create_tables()


