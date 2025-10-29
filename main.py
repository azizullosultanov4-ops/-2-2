# "проццес разбиения кодов декомпозция"
# PyQt6 используется для десктопных приложений

# import sys
# from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout

# app = QApplication(sys.argv)

# window  = QWidget()
# window.setWindowTitle("Простое окно!")

# label = QLabel("Пивет, PyQt6!")
# button = QPushButton("Нажми меня")

# layout = QVBoxLayout()
# layout.addWidget(label )
# layout.addWidget(button)
# window.setLayout(layout)


# window.show()
# sys.exit(app.exec())


# import sys 
# from PyQt6.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout, QLineEdit

# class MainWindow(QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("Окно c домашней работой  ")
#         self.init_ui()

#     def init_ui(self):
#         self.label = QLabel("Привет - Nursultan agay")
#         self.button = QPushButton("Покзать текст!")
#         self.button.clicked.connect(self.on_click)
#         self.line = QLineEdit()

#         layout = QVBoxLayout()
#         layout.addWidget(self.label)
#         layout.addWidget(self.button)
#         layout.addWidget(self.line)
#         self.setLayout(layout)

#     def on_click(self):
#         text = self.line.text()
#         self.label.setText(text)
       

# def main():
#         app = QApplication(sys.argv)
#         window = MainWindow()
#         window.show()
#         sys.exit(app.exec())

# if __name__ == "__main__":
#         main()



