from PyQt5.QtWidgets import (
    QApplication, QWidget, QComboBox, QLabel, QVBoxLayout
)
from PyQt5.QtCore import Qt

jadval = {
    "Dushanba": ["Matematika", "Fizika"], 
    "Seshanba": ["Ingliz tili", "Tarix"]
}

class Schedule(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Dars Jadvali")
        self.resize(400, 250)
        self.schedule = jadval

        self.setStyleSheet("""
            QWidget {
                background-color: #1e1e2e;
                font-family: 'Segoe UI', sans-serif;
            }
            QComboBox {
                background-color: #313244;
                color: #cdd6f4;
                border: 2px solid #cba6f7;
                border-radius: 8px;
                padding: 8px 12px;
                font-size: 16px;
                font-weight: bold;
            }
            QComboBox::drop-down {
                border: 2px;
            }
            QComboBox QAbstractItemView {
                background-color: #313244;
                color: #cdd6f4;
                selection-background-color: #cba6f7;
                selection-color: #1e1e2e;
            }
            QLabel {
                color: #b4befe;
                font-size: 18px;
                font-weight: 500;
                background-color: #252538;
                border-radius: 10px;
                padding: 15px;
                margin-top: 10px;
            }
        """)

        self.vbox = QVBoxLayout()
        self.vbox.setContentsMargins(20, 20, 20, 20)
        self.vbox.setSpacing(15)

        self.combo = QComboBox()
        self.combo.addItems(self.schedule.keys())
        self.combo.currentTextChanged.connect(self.func)
        self.vbox.addWidget(self.combo)

        self.label = QLabel()
        self.label.setAlignment(Qt.AlignCenter)  
        self.vbox.addWidget(self.label)

        self.setLayout(self.vbox)
        
        self.func()

    def func(self):
        kun = self.combo.currentText()
        darslar = self.schedule.get(kun, [])
        matn = f"<b>📅 {kun} darslari:</b><br>"
        for i, dars in enumerate(darslar, 1):
            matn += f"{i}. {dars}<br>"
            
        self.label.setText(matn)

app = QApplication([])
win = Schedule()
win.show()
app.exec_()