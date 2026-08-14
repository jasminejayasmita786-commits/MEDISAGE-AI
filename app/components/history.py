import sqlite3
import os
from datetime import datetime
from app.common.logger import get_logger
from app.common.custom_exception import CustomException

logger = get_logger(__name__)

DB_DIR = "history_data"
os.makedirs(DB_DIR, exist_ok=True)
DB_PATH = os.path.join(DB_DIR, "chat_history.db")


def get_connection():
    return sqlite3.connect(DB_PATH)


def create_table():
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS chat_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                question TEXT NOT NULL,
                answer TEXT NOT NULL,
                chat_time TEXT NOT NULL
            )
        """)
        conn.commit()
        conn.close()
        logger.info("Chat history table ready.")
    except Exception as e:
        error_message = CustomException("Failed to create chat history table", e)
        logger.error(str(error_message))


def save_chat(question, answer):
    try:
        conn = get_connection()
        cursor = conn.cursor()
        chat_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cursor.execute(
            "INSERT INTO chat_history (question, answer, chat_time) VALUES (?, ?, ?)",
            (question, answer, chat_time)
        )
        conn.commit()
        conn.close()
        logger.info("Chat saved to history.")
    except Exception as e:
        error_message = CustomException("Failed to save chat", e)
        logger.error(str(error_message))


def get_history():
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT question, answer, chat_time FROM chat_history ORDER BY id ASC")
        rows = cursor.fetchall()
        conn.close()
        return rows
    except Exception as e:
        error_message = CustomException("Failed to fetch chat history", e)
        logger.error(str(error_message))
        return []


def clear_history():
    try:
        conn = get_connection()
        cursor = conn.cursor()
        cursor.execute("DELETE FROM chat_history")
        conn.commit()
        conn.close()
        logger.info("Chat history cleared.")
    except Exception as e:
        error_message = CustomException("Failed to clear chat history", e)
        logger.error(str(error_message))