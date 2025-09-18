from PyQt5.QtWidgets import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtPrintSupport import *
from datetime import datetime
from os.path import expanduser


def printTable(total: int, attempted: int, correct: int, timeTaken: int, tableWidget: QTableWidget):
    model = tableWidget.model()

    printer = QPrinter(QPrinter.PrinterResolution)
    printer.setOutputFormat(QPrinter.PdfFormat)
    printer.setPaperSize(QPrinter.A4)
    printer.setOrientation(QPrinter.Landscape)
    printer.setOutputFileName(QFileDialog.getSaveFileName(tableWidget, caption='Save Test Report', directory=expanduser('~')+'/Documents', filter='PDF Files(*.pdf)',)[0])

    doc = QTextDocument()

    html = """<html>
    <head>
    <style>
    table, th, td {
      border: 1px solid black;
      border-collapse: collapse;
      padding: 8px;
    }
    </style>
    </head>
    <body>""" + f"""
    <h1>Test Results</h1>
    <h3>Attempted: {attempted}/{total}</h3>
    <h3>Time Taken: {timeTaken // 60} min {timeTaken % 60} sec</h3>
    <h3>Correct: {correct}/{attempted}</h3>
    <h3>Score: {correct} out of {total} """ + """({0:.1f} %)</h3><br><br><hr>""".format(correct / total * 100)
    html += "<table><thead>"
    html += "<tr>"
    for c in range(model.columnCount()):
        html += "<th>{}</th>".format(model.headerData(c, Qt.Horizontal))

    html += "</tr></thead>"
    html += "<tbody>"
    for r in range(model.rowCount()):
        html += "<tr>"
        for c in range(model.columnCount()):
            html += "<td>{}</td>".format(model.index(r, c).data() or "")
        html += "</tr>"
    html += "</tbody></table></body></html>"
    doc.setHtml(html)
    doc.setPageSize(QSizeF(printer.pageRect().size()))
    doc.print_(printer)