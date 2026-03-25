from PySide6.QtWidgets import QApplication
from ui import PixQRApp
import sys

def main():
    app = QApplication(sys.argv)
    window = PixQRApp()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()