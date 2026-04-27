import sys
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLineEdit, QPushButton, QLabel


class MyApp(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Mini UI App")

        layout = QVBoxLayout()

        self.input_field = QLineEdit()
        self.input_field.setPlaceholderText("Введите текст...")

        self.button = QPushButton("Показать")

        self.label = QLabel("...")

        layout.addWidget(self.input_field)
        layout.addWidget(self.button)
        layout.addWidget(self.label)

        self.setLayout(layout)

        self.button.clicked.connect(self.show_text)

    def show_text(self):
        text = self.input_field.text()

        if text.strip() == "":
            self.label.setText("Введите текст!")
        else:
            self.label.setText(text)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyApp()
    window.show()
    sys.exit(app.exec())