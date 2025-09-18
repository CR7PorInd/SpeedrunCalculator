from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from typing import List
from printer import printTable
from Sum import Sum


class ResultScreen(QWidget):
    answers = []
    def __init__(self, questions: List[Sum], answers: List[int], attempted: int, timeTaken: int):
        super().__init__()
        self.questions = questions
        self.answers = answers
        self.attempted = attempted
        self.timeTaken = timeTaken
        self.columnLayout = QVBoxLayout(self)
        self.setLayout(self.columnLayout)
        self.columnLayout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setWindowTitle("New Test Results")
        self.setStyleSheet("""
        QLabel {
        font-size: 30pt;
        }
        """)

        self.timeLabel = QLabel(self)
        self.timeLabel.setText(f"Time Taken: {timeTaken // 60}:{timeTaken % 60}")
        self.columnLayout.addWidget(self.timeLabel)

        self.attemptedLabel = QLabel(self)
        self.attemptedLabel.setText(f"Attempted: {attempted}/{len(questions)}")
        self.columnLayout.addWidget(self.attemptedLabel)

        self.correctLabel = QLabel(self)
        self.correctLabel.setText(f"Correct: {self.getCorrect}/{len(answers)}")
        self.columnLayout.addWidget(self.correctLabel)

        self.scoreLabel = QLabel(self)
        self.scoreLabel.setText(f"Score: {self.getCorrect} out of {len(self.questions)} " + "({0:.1f} %)".format(self.getCorrect / len(questions) * 100))
        self.columnLayout.addWidget(self.scoreLabel)

        self.questionsTable = QTableWidget(len(self.questions), 5, self)
        self.questionsTable.setHorizontalHeaderItem(0, QTableWidgetItem("Sl.No"))
        self.questionsTable.setHorizontalHeaderItem(1, QTableWidgetItem("Question"))
        self.questionsTable.setHorizontalHeaderItem(2, QTableWidgetItem("Answer"))
        self.questionsTable.setHorizontalHeaderItem(3, QTableWidgetItem("Right Answer"))
        self.questionsTable.setHorizontalHeaderItem(4, QTableWidgetItem("Correct"))
        self.questionsTable.setMinimumSize(700, 500)
        self.questionsTable.horizontalHeader().setSectionsMovable(False)
        self.questionsTable.horizontalHeader().setStretchLastSection(True)
        self.questionsTable.setColumnWidth(0, 100)
        self.questionsTable.setColumnWidth(1, 225)
        self.questionsTable.setColumnWidth(2, 175)
        self.questionsTable.setColumnWidth(3, 150)
        self.questionsTable.setColumnWidth(4, 75)
        self.questionsTable.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.columnLayout.addWidget(self.questionsTable)

        for index, item in enumerate(self.answers):
            self.questionsTable.setItem(index, 0, QTableWidgetItem(f"{index + 1}"))
            self.questionsTable.setItem(index, 1, QTableWidgetItem(self.questions[index].question))
            self.questionsTable.setItem(index, 2, QTableWidgetItem(f"{item}"))
            self.questionsTable.setItem(index, 3, QTableWidgetItem(f"{self.questions[index].answer}"))
            self.questionsTable.setItem(index, 4, QTableWidgetItem(f"{self.questions[index].answer == item}"))

        self.setFixedSize(960, 600)
        printTable(len(questions), attempted, self.getCorrect, timeTaken, self.questionsTable)
        self.show()

    @property
    def getCorrect(self):
        correct = 0
        for index, item in enumerate(self.answers):
            if self.questions[index].answer == item:
                correct += 1
        return correct
