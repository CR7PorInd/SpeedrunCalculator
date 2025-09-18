from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *

from TestWindow import TestWindow


class HomeScreen(QWidget):
    def __init__(self):
        super().__init__()
        self.setFixedSize(800, 600)
        self.setWindowTitle("Speedrun Calculator")

        self.sumCount = 10
        self.minuteCount = 1

        self.formLayout = QFormLayout(self)
        self.setLayout(self.formLayout)

        self.sumRow = QHBoxLayout(self)
        self.sumSlider = QSlider(self, orientation=Qt.Orientation.Horizontal)
        self.sumSlider.setRange(0, 100)
        self.sumSlider.setSingleStep(5)
        self.sumSlider.setMinimumWidth(400)
        self.sumSlider.setValue(int(self.sumCount))
        self.sumSlider.valueChanged.connect(self.changeSliderValue)
        self.sumLabel = QLabel(self)
        self.sumLabel.setText(f"{self.sumCount}")
        self.sumRow.addSpacing(50)
        self.sumRow.addWidget(self.sumSlider)
        self.sumRow.addSpacing(50)
        self.sumRow.addWidget(self.sumLabel)

        self.formLayout.addRow(QLabel("No.of sums"), self.sumRow)

        self.minuteRow = QHBoxLayout(self)
        self.minuteSlider = QSlider(self, orientation=Qt.Orientation.Horizontal)
        self.minuteSlider.setRange(0, 15)
        self.minuteSlider.setSingleStep(1)
        self.minuteSlider.setMinimumWidth(400)
        self.minuteSlider.setValue(int(self.minuteCount))
        self.minuteSlider.valueChanged.connect(self.changeMinuteValue)
        self.minuteLabel = QLabel(self)
        self.minuteLabel.setText(f"{self.minuteCount} min")
        self.minuteRow.addSpacing(50)
        self.minuteRow.addWidget(self.minuteSlider)
        self.minuteRow.addSpacing(50)
        self.minuteRow.addWidget(self.minuteLabel)

        self.formLayout.addRow(QLabel("Time limit"), self.minuteRow)

        self.startButton = QPushButton(self)
        self.startButton.clicked.connect(self.startTest)
        self.startButton.setText("Start Button")
        self.formLayout.addWidget(self.startButton)

        self.show()

    def changeSliderValue(self, value: float):
        self.sumCount = int(value)
        self.sumLabel.setText(f"{int(value)}")

    def changeMinuteValue(self, value: float):
        self.minuteCount = int(value)
        self.minuteLabel.setText(f"{int(value)} min")

    def startTest(self):
        self.window = TestWindow(self.sumCount, self.minuteCount)
        self.close()
