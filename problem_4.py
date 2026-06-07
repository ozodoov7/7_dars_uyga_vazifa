from PyQt5.QtWidgets import (
    QApplication, QWidget, QComboBox, QLineEdit, QVBoxLayout,
    QLabel, QPushButton
)

dokon={ "Olma": 5000, "Banan": 7000, "Sut": 12000 }
Dizayn_Stili = """
    /* Umumiy oyna foni */
    QWidget {
        background-color: #f5f7fa;
        font-family: 'Segoe UI', Helvetica, Arial, sans-serif;
        color: #2d3748;
    }
 
    /* Label - Sarlavhalar */
    QLabel {
        font-size: 13px;
        color: #4a5568;
        font-weight: 500;
    }
 
    /* Natija labellar */
    QLabel#total_label {
        font-size: 18px;
        font-weight: bold;
        color: #2d6a4f;
        background-color: #d8f3dc;
        padding: 12px;
        border: 2px solid #52b788;
        border-radius: 6px;
        margin: 8px 0px;
    }
 
    QLabel#bonus_label {
        font-size: 14px;
        font-weight: bold;
        color: #f77f00;
        background-color: #ffe8cc;
        padding: 10px;
        border: 2px dashed #ffb703;
        border-radius: 5px;
        margin: 5px 0px;
    }
 
    /* QComboBox - Mahsulot tanlovchi */
    QComboBox {
        background-color: #ffffff;
        border: 2px solid #cbd5e1;
        border-radius: 6px;
        padding: 8px 12px;
        font-size: 14px;
        color: #1a202c;
        margin-bottom: 10px;
    }
 
    QComboBox:hover {
        border: 2px solid #3182ce;
    }
 
    QComboBox::drop-down {
        border: none;
        background-color: #3182ce;
        width: 30px;
    }
 
    QComboBox::down-arrow {
        image: none;
        color: white;
    }
 
    /* QComboBox dropdown menu */
    QComboBox QAbstractItemView {
        background-color: #ffffff;
        border: 1px solid #cbd5e1;
        border-radius: 4px;
        selection-background-color: #3182ce;
        selection-color: white;
    }
 
    /* QLineEdit - Miqdor kiritish */
    QLineEdit {
        background-color: #ffffff;
        border: 2px solid #cbd5e1;
        border-radius: 6px;
        padding: 10px 12px;
        font-size: 14px;
        color: #1a202c;
        margin-bottom: 10px;
    }
 
    QLineEdit:focus {
        border: 2px solid #3182ce;
        background-color: #f0f9ff;
    }
 
    QLineEdit::placeholder {
        color: #a0aec0;
    }
 
    /* QPushButton - Hisoblash tugmasi */
    QPushButton {
        background-color: #3182ce;
        color: white;
        border: none;
        border-radius: 6px;
        padding: 12px 20px;
        font-size: 14px;
        font-weight: 600;
        margin-top: 10px;
    }
 
    QPushButton:hover {
        background-color: #2c5aa0;
    }
 
    QPushButton:pressed {
        background-color: #1e40af;
    }
 
    QPushButton:disabled {
        background-color: #cbd5e1;
        color: #718096;
    }
"""

class MArket(QWidget):
    def __init__(self):
        super().__init__()
        self.setStyleSheet(Dizayn_Stili)
        self.resize(300,230)
        self.setWindowTitle("Market")

        self.vbox=QVBoxLayout()

        self.dokon=dokon
        
        self.combo=QComboBox()
        self.combo.addItems(self.dokon.keys())
        self.vbox.addWidget(self.combo)

        self.amount=QLineEdit()
        self.amount.setPlaceholderText("Miqdorni kiriting: ")
        self.vbox.addWidget(self.amount)

        self.total=QLabel("Umumiy: ")
        self.vbox.addWidget(self.total)

        self.bonus=QLabel()
        self.vbox.addWidget(self.bonus)

        self.btn=QPushButton("Calculate")
        self.btn.clicked.connect(self.func)
        self.vbox.addWidget(self.btn)
        
        self.setLayout(self.vbox)

    def func(self):
        a=self.combo.currentText()
        b=self.dokon[a]
        c=int(self.amount.text())
        self.total.setText(str(b*c))
        if b*c> 100_000:
            self.bonus.setText("Chegirma qo'llandi!")

app=QApplication([])
win=MArket()
win.show()
app.exec_()