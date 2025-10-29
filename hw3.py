# import sys
# from PyQt6.QtWidgets import(
#     QApplication, QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout
# )


# class Window(QWidget):
#     def __init__(self):
#         super().__init__()


#         self.setWindowTitle("Окно от Азизулло  ")

#         self.label = QLabel("Введите текст и нажмите эту кнопку ")
#         self.line = QLineEdit()
#         self.button = QPushButton("Показть текст ")
#         self.exit_button = QPushButton(" Выход!")
        
#         self.button.clicked.connect(self.show_text)
#         self.exit_button.clicked.connect(self.close_app)

#         layout = QVBoxLayout()
#         layout.addWidget(self.label)
#         layout.addWidget(self.line)
#         layout.addWidget(self.button)
#         layout.addWidget(self.exit_button)
#         self.setLayout(layout)


#     def show_text(self):
#         text = self.line.text()
#         self.label.setText(text if text else "Пустое поле! ")   

#     def close_app(self):
#         QApplication.quit()

# if __name__ == "__main__":
#     app = QApplication(sys.argv)
#     window =Window()
#     window.show()
#     sys.exit(app.exec())


