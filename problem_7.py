from PyQt5.QtWidgets import (
    QApplication, QWidget, QLineEdit, QVBoxLayout, QLabel
)
books=["Python Asoslari", "Flask Dasturlash", "Sun'iy Intellekt"]
class Library(QWidget):
    def __init__(self):
        super().__init__()
        self.resize(200, 175)
        self.setWindowTitle("Library")
        self.books=books
        self.vbox=QVBoxLayout()

        self.input=QLineEdit()
        self.input.setPlaceholderText("Kitob nomini kiriting: ")
        self.input.textChanged.connect(self.func)
        self.vbox.addWidget(self.input)

        self.label=QLabel()
        self.vbox.addWidget(self.label)

        self.setLayout(self.vbox)

    def func(self):
        for i in self.books:
            if self.input.text() in i:
                self.label.setText(i)

app=QApplication([])
win=Library()
win.show()
app.exec_()
