import random
from PyQt5.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QPushButton, QLabel
)
from PyQt5.QtCore import Qt

ismlar = [
    "Asadbek",
    "Shahlo",
    "Doston",
    "Madina",
    "Jasur",
    "Laylo",
    "Sardor",
    "Nigora",
    "Bekzod",
    "Dilnoza",
]
class Rand_choice(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Randomize")
        self.resize(300,175)
        self.names=ismlar

        self.vbox=QVBoxLayout()
        self.btn=QPushButton("Tanlash")
        self.btn.clicked.connect(self.func)
        self.vbox.addWidget(self.btn)

        self.label=QLabel()
        self.label.setAlignment(Qt.AlignCenter)
        self.vbox.addWidget(self.label)

        self.setLayout(self.vbox)

    def func(self):
        a=random.choice(self.names)
        self.label.setText(a)

app=QApplication([])
win=Rand_choice()
win.show()
app.exec_()