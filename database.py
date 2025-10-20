import sqlite3
import hashlib

class Database:
    def __init__(self, db_name='users.db'):
        self.db_name = db_name
        self.init_database()

    def init_database(self):
        """Инициализация базы данных"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE NOT NULL,
                password TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        conn.commit()
        conn.close()

    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()

    def register_user(self, username, password):
        if len(password) < 3:
            return False, "Пароль должен содержать минимум 3 символа"

        if len(username) < 1:
            return False, "Логин не может быть пустым"

        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        try:
            hashed_password = self.hash_password(password)
            cursor.execute(
                "INSERT INTO users (username, password) VALUES (?, ?)",
                (username, hashed_password)
            )
            conn.commit()
            return True, "Регистрация успешна"
        except sqlite3.IntegrityError:
            return False, "Пользователь с таким логином уже существует"
        except Exception as e:
            return False, f"Ошибка регистрации: {str(e)}"
        finally:
            conn.close()

    def login_user(self, username, password):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        try:
            hashed_password = self.hash_password(password)
            cursor.execute(
                "SELECT * FROM users WHERE username = ? AND password = ?",
                (username, hashed_password)
            )
            user = cursor.fetchone()

            if user:
                return True, "Авторизация успешна", username
            else:
                return False, "Неверный логин или пароль", None
        except Exception as e:
            return False, f"Ошибка авторизации: {str(e)}", None
        finally:
            conn.close()

    def user_exists(self, username):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id FROM users WHERE username = ?",
            (username,)
        )
        user = cursor.fetchone()
        conn.close()

        return user is not None
