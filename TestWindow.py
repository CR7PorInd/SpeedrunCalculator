from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from sumgenerator import generateSums, Sum
from ResultScreen import ResultScreen


class TestWindow(QWidget):
    answers = []
    attempted = 0
    secondsElapsed = 0
    def __init__(self, sumCount: int, minuteCount: int):
        super().__init__()
        self.setWindowTitle("Speedrun Calculator: New Test")
        self.setFixedSize(540, 900)

        self.sumCount = sumCount
        self.minuteCount = minuteCount
        self.currentSum = 0
        self.questions = generateSums(sumCount)

        self.formLayout = QFormLayout(self)
        self.setLayout(self.formLayout)

        self.currentSumProgress = QProgressBar(self)
        self.currentSumProgress.setOrientation(Qt.Orientation.Horizontal)
        self.currentSumProgress.setRange(0, self.sumCount)
        self.currentSumProgress.setValue(self.currentSum + 1)
        self.currentSumProgress.setTextVisible(False)
        self.currentSumProgress.setStyleSheet("""
        QProgressBar::chunk{
        background-color: dodgerblue;
        }
        """)
        self.currentSumProgress.show()
        self.currentSumLabel = QLabel()
        self.currentSumLabel.setText(f"{self.currentSum + 1} of {self.sumCount}")
        self.formLayout.addRow(self.currentSumLabel, self.currentSumProgress)

        self.timeProgress = QProgressBar(self)
        self.timeProgress.setOrientation(Qt.Orientation.Horizontal)
        self.timeProgress.setRange(0, self.minuteCount * 60)
        self.timeProgress.setValue(self.minuteCount * 60)
        self.timeProgress.setTextVisible(False)
        self.timeProgress.setStyleSheet("""
               QProgressBar::chunk{
               background-color: crimson;
               }
               """)
        self.timeProgress.show()
        self.timeLabel = QLabel()
        self.timeLabel.setText(f"{self.minuteCount}:00")
        self.formLayout.addRow(self.timeLabel, self.timeProgress)

        self.mainSumLabel = QLabel()
        self.mainSumLabel.setMinimumSize(200, 400)
        self.showSum()
        self.mainSumLabel.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.formLayout.addWidget(self.mainSumLabel)
        self.mainSumLabel.setFont(QFont('Courier New', 50, weight=QFont.Weight.Thin, italic=True))
        self.mainSumLabel.setStyleSheet("""
        QLabel {
        font-size: 75pt;
        font-family: Courier New;
        }
        """)
        self.mainSumLabel.show()

        self.sumEntry = QLineEdit(self)
        self.sumEntry.setValidator(QIntValidator())
        self.sumEntry.returnPressed.connect(self.advance)
        self.sumEntry.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.sumEntry.setStyleSheet(
            """
            QLineEdit {
            padding: 16px;
            font-size: 30pt;
            }
            """
        )
        self.formLayout.addWidget(self.sumEntry)

        self.testTimer = QTimer()
        self.testTimer.timeout.connect(self.timeTest)
        self.testTimer.start(1000)

        self.showMaximized()

    def showSum(self):
        self.currentSumLabel.setText(f"{self.currentSum + 1} of {self.sumCount}")
        self.currentSumProgress.setValue(self.currentSum + 1)
        self.mainSumLabel.setText(self.questions[self.currentSum].question)

    def timeTest(self):
        self.secondsElapsed += 1
        self.timeProgress.setValue((self.minuteCount * 60) - self.secondsElapsed)
        m, s = ((self.minuteCount * 60) - self.secondsElapsed) // 60, ((self.minuteCount * 60) - self.secondsElapsed) % 60
        self.timeLabel.setText(f"{m}:{s}")
        if self.secondsElapsed == (self.minuteCount * 60):
            self.testTimer.stop()
            self.result = ResultScreen(self.questions, self.answers, self.attempted, self.secondsElapsed)
            self.close()

    def advance(self):
        if self.sumEntry.text() == "":
            self.sumEntry.setText("0")
        self.answers.insert(self.currentSum, int(self.sumEntry.text()))
        print(self.questions, len(self.questions))
        print(self.questions[self.currentSum], self.answers[self.currentSum], self.currentSum, self.sumCount)
        self.attempted += 1
        self.currentSum += 1
        if self.sumCount == self.currentSum:
            self.result = ResultScreen(self.questions, self.answers, self.attempted, self.secondsElapsed)
            self.close()
            return
        self.sumEntry.clear()
        self.showSum()
