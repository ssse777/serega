import sys
import os
import random
from PyQt5.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout,
                             QLabel, QPushButton, QLineEdit, QStackedWidget,
                             QMessageBox, QDialog)
from PyQt5.QtCore import QTimer, Qt
from PyQt5.QtGui import QPainter, QColor, QFont

from database import Database

class RegisterDialog(QDialog):
    def __init__(self, db, parent=None):
        super().__init__(parent)
        self.db = db
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle('Регистрация')
        self.setFixedSize(700, 500)
        self.setStyleSheet("""
            background-color: white;
            color: black;
            font-family: Arial;
        """)

        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(60, 40, 60, 40)
       
        title = QLabel("Регистрация")
        title.setStyleSheet("""
            font-size: 32px;
            font-weight: bold;
            color: black;
            margin-bottom: 30px;
            text-align: center;
        """)
        title.setAlignment(Qt.AlignCenter)

        input_style = """
            QLineEdit {
                background-color: transparent;
                border: 2px solid #cccccc;
                border-radius: 8px;
                padding: 15px;
                color: black;
                font-size: 16px;
                min-height: 50px;
                margin-bottom: 5px;
            }
            QLineEdit:focus {
                border-color: #2196F3;
            }
        """
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Логин или e-mail")
        self.username_input.setMinimumHeight(50)
        self.username_input.setStyleSheet(input_style)

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Пароль")
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setMinimumHeight(50)
        self.password_input.setStyleSheet(input_style)

        self.confirm_password_input = QLineEdit()
        self.confirm_password_input.setPlaceholderText("Подтвердите пароль")
        self.confirm_password_input.setEchoMode(QLineEdit.Password)
        self.confirm_password_input.setMinimumHeight(50)
        self.confirm_password_input.setStyleSheet(input_style)

        self.register_btn = QPushButton("Зарегистрироваться")
        self.register_btn.setMinimumHeight(60)
        self.register_btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 15px;
                font-size: 18px;
                font-weight: bold;
                border-radius: 8px;
                min-height: 60px;
                margin-top: 10px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #3d8b40;
            }
        """)
        self.register_btn.clicked.connect(self.register)
   
        self.cancel_btn = QPushButton("Отмена")
        self.cancel_btn.setMinimumHeight(50)
        self.cancel_btn.setStyleSheet("""
            QPushButton {
                background-color: #757575;
                color: white;
                border: none;
                padding: 12px;
                font-size: 16px;
                border-radius: 6px;
                min-height: 50px;
                margin-top: 10px;
            }
            QPushButton:hover {
                background-color: #616161;
            }
            QPushButton:pressed {
                background-color: #424242;
            }
        """)
        self.cancel_btn.clicked.connect(self.reject)

        layout.addWidget(title)
        layout.addWidget(self.username_input)
        layout.addWidget(self.password_input)
        layout.addWidget(self.confirm_password_input)
        layout.addWidget(self.register_btn)
        layout.addWidget(self.cancel_btn)
        layout.addStretch()

        self.setLayout(layout)

    def register(self):
        username = self.username_input.text().strip()
        password = self.password_input.text()
        confirm_password = self.confirm_password_input.text()

        if not username or not password:
            QMessageBox.warning(self, "Ошибка", "Заполните все поля")
            return

        if len(password) < 3:
            QMessageBox.warning(self, "Ошибка",
                                "Пароль должен содержать минимум 3 символа")
            return

        if password != confirm_password:
            QMessageBox.warning(self, "Ошибка", "Пароли не совпадают")
            return

        success, message = self.db.register_user(username, password)

        if success:
            QMessageBox.information(self, "Успех", message)
            self.accept()
        else:
            QMessageBox.critical(self, "Ошибка", message)

class LoginWindow(QWidget):
    def __init__(self, db, main_app):
        super().__init__()
        self.db = db
        self.main_app = main_app
        self.initUI()

    def initUI(self):
        self.setWindowTitle('Пинг-Понг - Авторизация')
        self.setFixedSize(700, 500)
        self.setStyleSheet("""
            background-color: white;
            color: black;
            font-family: Arial;
        """)

        layout = QVBoxLayout()
        layout.setSpacing(20)
        layout.setContentsMargins(60, 40, 60, 40)
 
        title = QLabel("Вход")
        title.setStyleSheet("""
            font-size: 32px;
            font-weight: bold;
            color: black;
            margin-bottom: 30px;
            text-align: center;
        """)
        title.setAlignment(Qt.AlignCenter)

        input_style = """
            QLineEdit {
                background-color: transparent;
                border: 2px solid #cccccc;
                border-radius: 8px;
                padding: 15px;
                color: black;
                font-size: 16px;
                min-height: 50px;
                margin-bottom: 5px;
            }
            QLineEdit:focus {
                border-color: #4CAF50;
            }
        """
        self.username_input = QLineEdit()
        self.username_input.setPlaceholderText("Логин или e-mail")
        self.username_input.setMinimumHeight(50)
        self.username_input.setStyleSheet(input_style)

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Пароль")
        self.password_input.setEchoMode(QLineEdit.Password)
        self.password_input.setMinimumHeight(50)
        self.password_input.setStyleSheet(input_style)

        self.remember_me_layout = QHBoxLayout()
        self.remember_me = QPushButton("✓ Запомнить меня")
        self.remember_me.setCheckable(True)
        self.remember_me.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                color: black;
                border: 2px solid #cccccc;
                border-radius: 6px;
                padding: 10px;
                font-size: 14px;
                text-align: left;
                min-height: 40px;
            }
            QPushButton:checked {
                background-color: #4CAF50;
                color: white;
                border-color: #4CAF50;
            }
        """)
        self.remember_me.setChecked(True)
        self.remember_me_layout.addWidget(self.remember_me)
        self.remember_me_layout.addStretch()

        self.login_btn = QPushButton("Войти")
        self.login_btn.setMinimumHeight(60)
        self.login_btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 15px;
                font-size: 18px;
                font-weight: bold;
                border-radius: 8px;
                min-height: 60px;
                margin-top: 10px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #3d8b40;
            }
        """)
        self.login_btn.clicked.connect(self.login)

        self.register_btn = QPushButton("Регистрация")
        self.register_btn.setMinimumHeight(50)
        self.register_btn.setStyleSheet("""
            QPushButton {
                background-color: #2196F3;
                color: white;
                border: none;
                padding: 12px;
                font-size: 16px;
                border-radius: 6px;
                min-height: 50px;
                margin-top: 10px;
            }
            QPushButton:hover {
                background-color: #1976D2;
            }
            QPushButton:pressed {
                background-color: #0D47A1;
            }
        """)
        self.register_btn.clicked.connect(self.show_register_dialog)

        layout.addWidget(title)
        layout.addWidget(self.username_input)
        layout.addWidget(self.password_input)
        layout.addLayout(self.remember_me_layout)
        layout.addWidget(self.login_btn)
        layout.addWidget(self.register_btn)
        layout.addStretch()

        self.setLayout(layout)

    def show_register_dialog(self):
        dialog = RegisterDialog(self.db, self)
        result = dialog.exec_()

        if result == QDialog.Accepted:
            self.username_input.setText(dialog.username_input.text())
            self.password_input.setFocus()

    def login(self):
        username = self.username_input.text().strip()
        password = self.password_input.text()

        if not username or not password:
            QMessageBox.warning(self, "Ошибка", "Заполните все поля")
            return

        if len(password) < 3:
            QMessageBox.warning(self, "Ошибка",
                                "Пароль должен содержать минимум 3 символа")
            return

        success, message, logged_username = self.db.login_user(
            username, password)

        if success:
            QMessageBox.information(self, "Успех", message)
            self.main_app.show_game_window(logged_username)
        else:
            QMessageBox.critical(self, "Ошибка", message)

class PongGame(QWidget):
    def __init__(self, username):
        super().__init__()
        self.username = username
        self.initUI()
        self.initGame()

    def initUI(self):
        self.setWindowTitle(f'Пинг-Понг - Игрок: {self.username}')
        self.setFixedSize(800, 600)
        self.setStyleSheet("background-color: #2b2b2b; color: white;")

        self.setFocusPolicy(Qt.StrongFocus)

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(20)

        info_layout = QHBoxLayout()

        self.player_info = QLabel(f"Игрок: {self.username}")
        self.player_info.setStyleSheet("""
            color: #e0e0e0;
            font-size: 16px;
            font-weight: bold;
            padding: 8px 16px;
            background-color: #3a3a3a;
            border-radius: 5px;
            border: 1px solid #555555;
        """)

        self.player1_score = 0
        self.player2_score = 0

        self.score_label = QLabel("0 : 0")
        self.score_label.setStyleSheet("""
            color: #e0e0e0;
            font-size: 24px;
            font-weight: bold;
            padding: 10px 20px;
            background-color: #3a3a3a;
            border-radius: 8px;
            min-width: 100px;
            border: 1px solid #555555;
        """)
        self.score_label.setAlignment(Qt.AlignCenter)

        info_layout.addWidget(self.player_info)
        info_layout.addStretch()
        info_layout.addWidget(self.score_label)
        info_layout.addStretch()

        control_layout = QHBoxLayout()
        control_layout.setSpacing(15)

        self.start_button = QPushButton("Старт")
        self.start_button.setMinimumHeight(50)
        self.start_button.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                padding: 12px 25px;
                font-size: 16px;
                font-weight: bold;
                border-radius: 6px;
                min-width: 100px;
                min-height: 50px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #3d8b40;
            }
        """)
        self.start_button.clicked.connect(self.startGame)

        self.logout_button = QPushButton("Выйти")
        self.logout_button.setMinimumHeight(50)
        self.logout_button.setStyleSheet("""
            QPushButton {
                background-color: #f44336;
                color: white;
                border: none;
                padding: 12px 25px;
                font-size: 16px;
                font-weight: bold;
                border-radius: 6px;
                min-width: 100px;
                min-height: 50px;
            }
            QPushButton:hover {
                background-color: #da190b;
            }
            QPushButton:pressed {
                background-color: #c40800;
            }
        """)
        self.logout_button.clicked.connect(self.logout)

        control_layout.addStretch()
        control_layout.addWidget(self.start_button)
        control_layout.addWidget(self.logout_button)
        control_layout.addStretch()

        main_layout.addLayout(info_layout)
        main_layout.addStretch()
        main_layout.addLayout(control_layout)

        self.setLayout(main_layout)

    def logout(self):
        reply = QMessageBox.question(
            self, 'Подтверждение',
            'Вы уверены, что хотите выйти?',
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if reply == QMessageBox.Yes:
            self.main_app.show_login_window()

    def initGame(self):
        self.width = 600
        self.height = 400

        self.paddle_width = 15
        self.paddle_height = 80
        self.paddle_speed = 8

        self.ball_size = 18
        self.ball_speed_x = 5
        self.ball_speed_y = 5

        self.resetPositions()

        self.timer = QTimer()
        self.timer.timeout.connect(self.updateGame)
        self.game_running = False

        self.keys_pressed = {
            Qt.Key_W: False,
            Qt.Key_S: False,
            Qt.Key_Up: False,
            Qt.Key_Down: False
        }
        
    def resetPositions(self):
        self.player1_y = self.height // 2 - self.paddle_height // 2
        self.player2_y = self.height // 2 - self.paddle_height // 2

        self.ball_x = self.width // 2 - self.ball_size // 2
        self.ball_y = self.height // 2 - self.ball_size // 2

        self.ball_speed_x = random.choice([-5, 5])
        self.ball_speed_y = random.choice([-4, -3, 3, 4])

    def startGame(self):
        if not self.game_running:
            self.game_running = True
            self.timer.start(16)
            self.setFocus()
            self.update()

    def pauseGame(self):
        if self.game_running:
            self.game_running = False
            self.timer.stop()
            self.update()

    def updateScore(self):
        score_text = f"{self.player1_score} : {self.player2_score}"
        self.score_label.setText(score_text)

    def updateGame(self):
        if not self.game_running:
            return

        self.ball_x += self.ball_speed_x
        self.ball_y += self.ball_speed_y

        if self.ball_y <= 0 or self.ball_y >= self.height - self.ball_size:
            self.ball_speed_y = -self.ball_speed_y

        if (self.ball_x <= self.paddle_width and
                self.ball_y + self.ball_size >= self.player1_y and
                self.ball_y <= self.player1_y + self.paddle_height):
            self.ball_speed_x = abs(self.ball_speed_x)
            self.ball_speed_y += random.uniform(-0.8, 0.8)

        if (self.ball_x >= self.width - self.paddle_width - self.ball_size and
                self.ball_y + self.ball_size >= self.player2_y and
                self.ball_y <= self.player2_y + self.paddle_height):
            self.ball_speed_x = -abs(self.ball_speed_x)
            self.ball_speed_y += random.uniform(-0.8, 0.8)

        if self.ball_x < 0:
            self.player2_score += 1
            self.updateScore()
            self.resetPositions()
            self.pauseGame()
            QTimer.singleShot(1000, self.startGame)
        elif self.ball_x > self.width:
            self.player1_score += 1
            self.updateScore()
            self.resetPositions()
            self.pauseGame()
            QTimer.singleShot(1000, self.startGame)

        if self.keys_pressed[Qt.Key_W] and self.player1_y > 0:
            self.player1_y -= self.paddle_speed
        if (self.keys_pressed[Qt.Key_S] and
                self.player1_y < self.height - self.paddle_height):
            self.player1_y += self.paddle_speed
        if self.keys_pressed[Qt.Key_Up] and self.player2_y > 0:
            self.player2_y -= self.paddle_speed
        if (self.keys_pressed[Qt.Key_Down] and
                self.player2_y < self.height - self.paddle_height):
            self.player2_y += self.paddle_speed

        max_speed = 10
        self.ball_speed_x = max(-max_speed, min(max_speed, self.ball_speed_x))
        self.ball_speed_y = max(-max_speed, min(max_speed, self.ball_speed_y))

        self.update()

    def keyPressEvent(self, event):
        key = event.key()
        if key in self.keys_pressed:
            self.keys_pressed[key] = True
        event.accept()

    def keyReleaseEvent(self, event):
        key = event.key()
        if key in self.keys_pressed:
            self.keys_pressed[key] = False
        event.accept()

    def focusInEvent(self, event):
        self.setFocus()
        event.accept()

    def focusOutEvent(self, event):
        for key in self.keys_pressed:
            self.keys_pressed[key] = False
        event.accept()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)

        x_offset = (800 - self.width) // 2
        y_offset = 20

        painter.fillRect(x_offset, y_offset, self.width,
                         self.height, QColor(40, 40, 40))

        painter.setPen(QColor(100, 100, 100))
        painter.setBrush(QColor(100, 100, 100))
        for i in range(0, self.height, 25):
            painter.drawRect(x_offset + self.width // 2 - 1,
                             y_offset + i, 2, 15)

        painter.setPen(QColor(100, 100, 100))
        painter.setBrush(QColor(50, 50, 50))
        painter.drawEllipse(x_offset + self.width // 2 - 40,
                            y_offset + self.height // 2 - 40, 80, 80)

        painter.setBrush(QColor(76, 175, 80))
        painter.drawRoundedRect(x_offset + 5, y_offset + self.player1_y,
                                self.paddle_width, self.paddle_height, 4, 4)

        painter.setBrush(QColor(33, 150, 243))
        painter.drawRoundedRect(
            x_offset + self.width - self.paddle_width - 5,
            y_offset + self.player2_y,
            self.paddle_width, self.paddle_height, 4, 4
        )

        painter.setBrush(QColor(255, 255, 255))
        painter.drawEllipse(
            int(x_offset + self.ball_x),
            int(y_offset + self.ball_y),
            self.ball_size, self.ball_size
        )

        painter.setPen(QColor(80, 80, 80))
        painter.setBrush(QColor(0, 0, 0, 0))
        painter.drawRect(x_offset, y_offset, self.width, self.height)

        painter.setPen(QColor(200, 200, 200))
        painter.setFont(QFont("Arial", 12, QFont.Bold))
        painter.drawText(20, y_offset + self.height + 40, "Игрок 1: W / S")
        painter.drawText(800 - 150, y_offset + self.height + 40,
                         "Игрок 2: ↑ / ↓")

        if (not self.game_running and
                self.player1_score == 0 and self.player2_score == 0):
            painter.setPen(QColor(255, 255, 255))
            painter.setFont(QFont("Arial", 20, QFont.Bold))
            painter.drawText(x_offset + self.width // 2 - 80,
                             y_offset + self.height // 2, "НАЖМИТЕ СТАРТ")
        elif not self.game_running:
            painter.setPen(QColor(255, 255, 255))
            painter.setFont(QFont("Arial", 20, QFont.Bold))
            painter.drawText(x_offset + self.width // 2 - 40,
                             y_offset + self.height // 2, "ПАУЗА")

        if not self.hasFocus() and self.game_running:
            painter.setPen(QColor(255, 193, 7))
            painter.setFont(QFont("Arial", 14, QFont.Bold))
            painter.drawText(x_offset + self.width // 2 - 150,
                             y_offset + 30, "Кликните на игру для управления")
class MainApp:
    def __init__(self):
        self.app = QApplication(sys.argv)
        self.db = Database()
        self.stacked_widget = QStackedWidget()

        self.login_window = LoginWindow(self.db, self)
        self.game_window = None

        self.stacked_widget.addWidget(self.login_window)
        self.stacked_widget.setCurrentIndex(0)

        self.stacked_widget.setWindowTitle("Пинг-Понг")
        self.stacked_widget.setFixedSize(700, 500)

    def show_game_window(self, username):
        if self.game_window:
            self.stacked_widget.removeWidget(self.game_window)
            self.game_window.deleteLater()

        self.game_window = PongGame(username)
        self.game_window.main_app = self

        self.stacked_widget.addWidget(self.game_window)
        self.stacked_widget.setCurrentWidget(self.game_window)
        self.stacked_widget.setFixedSize(800, 600)

    def show_login_window(self):
        if self.game_window:
            self.stacked_widget.removeWidget(self.game_window)
            self.game_window.deleteLater()
            self.game_window = None

        self.stacked_widget.setCurrentWidget(self.login_window)
        self.stacked_widget.setFixedSize(700, 500)

    def run(self):
        self.stacked_widget.show()
        return self.app.exec_()

def main():
    try:
        main_app = MainApp()
        result = main_app.run()
        sys.exit(result)

    except Exception as e:
        print(f"Произошла ошибка: {e}")
        QMessageBox.critical(None, "Ошибка", f"Произошла ошибка: {e}")
        return 1
    
if __name__ == '__main__':
    main()