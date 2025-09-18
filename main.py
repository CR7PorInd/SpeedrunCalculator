import sys
from PyQt5.QtWidgets import QApplication
from PyQt5.QtGui import QIcon

from HomeScreen import HomeScreen
import sumgenerator
from qt_material import apply_stylesheet


if __name__ == '__main__':
    app = QApplication(sys.argv)
    app.setWindowIcon(QIcon('icon.png'))
    app.setQuitOnLastWindowClosed(True)
    app.setStyle('Fusion')
    apply_stylesheet(app, theme='dark_blue.xml', invert_secondary=False)
    window = HomeScreen()

    sys.exit(app.exec_())

