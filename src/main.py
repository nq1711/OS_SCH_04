import sys
from PySide6.QtWidgets import QApplication, QLabel, QMainWindow


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("OS_SCH_04 - Round Robin Simulator")
        self.resize(900, 600)

        label = QLabel("OS_SCH_04 - Round Robin CPU Scheduling")
        label.setStyleSheet("font-size: 22px; padding: 20px;")

        self.setCentralWidget(label)


def main():
    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
