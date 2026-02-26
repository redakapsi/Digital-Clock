import sys
import os
from PyQt6.QtGui import QIcon, QFont, QFontDatabase
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout
from PyQt6.QtCore import QTime, QTimer, Qt, QDate

class DigitalClock(QWidget):
    def __init__(self):
        super().__init__()
        self.time_label = QLabel(self)
        self.date_label = QLabel(self)
        self.author_label = QLabel(self) 
        self.timer = QTimer(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Digital Clock")

        icon_path = os.path.join(os.path.dirname(__file__), "clocck.png")
        if os.path.exists(icon_path):
            self.setWindowIcon(QIcon(icon_path))
        else:
            print("Warning: Icon not found!")


        self.setGeometry(700, 300, 400, 220) 

        layout = QVBoxLayout()
        layout.addWidget(self.time_label)
        layout.addWidget(self.date_label)
        layout.addWidget(self.author_label) 
        self.setLayout(layout)

        self.setStyleSheet("background-color:black;")
        self.time_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.date_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.author_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.time_label.setStyleSheet("color:#26ff00; font-size:80px;")
        self.date_label.setStyleSheet("color:#26ff01; font-size:30px;")
        self.author_label.setStyleSheet("color:#ffffff; font-size:20px;")  


        font_path = os.path.join(os.path.dirname(__file__), "DS-DIGIB.TTF")
        if os.path.exists(font_path):
            font_id = QFontDatabase.addApplicationFont(font_path)
            if font_id != -1:
                font_family = QFontDatabase.applicationFontFamilies(font_id)[0]
                my_font = QFont(font_family)
            else:
                print("Warning: Font failed to load, using default font.")
                my_font = QFont("Arial")
        else:
            print("Warning: Font file not found, using default font.")
            my_font = QFont("Arial")

        self.time_label.setFont(my_font)
        self.date_label.setFont(my_font)
        self.author_label.setFont(QFont("Arial", 16, QFont.Weight.Bold)) 

    
        self.timer.timeout.connect(self.update_time)
        self.timer.timeout.connect(self.update_date)
        self.timer.start(1000)

     
        self.update_time()
        self.update_date()
        self.author_label.setText("BY REDA")  

    def update_time(self):
        current_time = QTime.currentTime().toString("hh:mm:ss AP")
        self.time_label.setText(current_time)

    def update_date(self):
        current_date = QDate.currentDate().toString("ddd / yyyy-MM-dd")
        self.date_label.setText(current_date)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    clock = DigitalClock()
    clock.show()
    sys.exit(app.exec())