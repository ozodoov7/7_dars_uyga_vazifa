from PyQt5.QtWidgets import (
    QApplication, QWidget, QComboBox, QVBoxLayout, QLabel
)

oyma_oy_byudjet = {
    "Yanvar": [1200000, 500000, 350000, 150000],
    "Fevral": [2000000, 800000, 400000],
    "Mart": [1500000, 600000, 200000, 300000],
    "Aprel": [1800000, 450000, 500000],
    "May": [2200000, 700000, 300000, 400000],
    "Iyun": [2500000, 900000, 600000],
    "Iyul": [1900000, 550000, 250000],
    "Avgust": [1300000, 400000, 350000, 200000],
    "Sentabr": [2100000, 850000, 450000],
    "Oktabr": [1700000, 650000, 300000]
}

#  Faqat setStylesheet lar AI dan olingan
style="""
            QComboBox {
                border: 2px solid #dcdde1;
                border-radius: 6px;
                padding: 5px 10px;
                font-size: 16px;
                color: #2f3640;
                background-color: #ffffff;
                min-width: 150px;
            }

            QComboBox:hover {
                border: 2px solid #35495e;
            }

            QComboBox:on {
                border: 2px solid #dcdde1;
            }

        """

class Budget(QWidget):
    def __init__(self):
        super().__init__()
        self.budget=oyma_oy_byudjet
        self.setWindowTitle("Xarajatlar")
        self.resize(300, 200)
        self.setStyleSheet("background-color: #f0f2f5;")

        self.vbox=QVBoxLayout()

        self.label_info=QLabel("Oyni tanlang: ")
        self.label_info.setStyleSheet("""
            font-size: 20px;
            font-weight: bold;
            color: #333333;
            margin-bottom: 10px;
        """)
        self.vbox.addWidget(self.label_info)
        
        self.combo=QComboBox()
        self.combo.addItems(self.budget.keys())
        self.combo.setStyleSheet(style)
        self.combo.currentTextChanged.connect(self.bills)
        self.vbox.addWidget(self.combo)

        self.label_bills=QLabel("")
        self.bills()
        self.vbox.addWidget(self.label_bills)

        self.setLayout(self.vbox)

    def bills(self):
        a=self.combo.currentText()
        b=self.budget.get(a, "Xatolik") 
        self.label_bills.setText(f"Xarajatlar: {sum(b)}")

app=QApplication([])
win=Budget()
win.show()
app.exec_()