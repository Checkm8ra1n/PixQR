# ui.py
from PySide6.QtWidgets import (
    QWidget, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QHBoxLayout, QComboBox, QColorDialog, QSpacerItem, QSizePolicy
)
from PySide6.QtGui import QColor
from PySide6.QtCore import Qt
from qr_generator import generate_qr_pixmap
from PySide6.QtWidgets import QFileDialog
from PySide6.QtWidgets import QApplication
import os
import tempfile

class PixQRApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PixQR")
        self.setFixedSize(400, 600)  # Altezza aumentata da 500 a 600
        self.setup_ui()

    def setup_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)
        self.setLayout(main_layout)

        # Input text/link
        self.input_label = QLabel("Enter text or link:")
        self.input_field = QLineEdit()
        main_layout.addWidget(self.input_label)
        main_layout.addWidget(self.input_field)

        # Generate button
        self.generate_btn = QPushButton("Generate QR")
        main_layout.addWidget(self.generate_btn)

        # Options layout
        options_layout = QHBoxLayout()
        options_layout.setSpacing(10)
        self.size_combo = QComboBox()
        self.size_combo.addItems(["Small", "Medium", "Large"])
        options_layout.addWidget(QLabel("Size:"))
        options_layout.addWidget(self.size_combo)

        self.qr_color_btn = QPushButton("QR Color")
        self.qr_color_btn.clicked.connect(self.pick_qr_color)
        options_layout.addWidget(self.qr_color_btn)

        self.bg_color_btn = QPushButton("Background Color")
        self.bg_color_btn.clicked.connect(self.pick_bg_color)
        options_layout.addWidget(self.bg_color_btn)

        main_layout.addLayout(options_layout)

        # QR Preview
        self.preview_label = QLabel("QR Preview")
        self.preview_label.setAlignment(Qt.AlignCenter)
        self.preview_label.setFixedSize(300, 300)
        self.preview_label.setStyleSheet(
            "background-color: #eee; border: 1px solid #ccc;"
        )
        main_layout.addWidget(self.preview_label, alignment=Qt.AlignCenter)

        # Spacer per creare uno spazio chiaro tra preview e pulsanti
        main_layout.addItem(QSpacerItem(20, 40, QSizePolicy.Minimum, QSizePolicy.Expanding))

        # Action buttons layout
        action_layout = QHBoxLayout()
        action_layout.setSpacing(20)
        self.save_btn = QPushButton("Save")
        self.copy_btn = QPushButton("Copy to Clipboard")
        action_layout.addWidget(self.save_btn)
        action_layout.addWidget(self.copy_btn)

        # Pulsanti in fondo
        main_layout.addLayout(action_layout)

        # Default colors
        self.qr_color = QColor(0, 0, 0)
        self.bg_color = QColor(255, 255, 255)
        self.generate_btn.clicked.connect(self.generate_qr)
        self.size_combo.currentIndexChanged.connect(self.generate_qr)
        self.save_btn.clicked.connect(self.save_qr)
        self.copy_btn.clicked.connect(self.copy_qr_file)

    # Color picker methods
    def pick_qr_color(self):
        color = QColorDialog.getColor()
        if color.isValid():
            self.qr_color = color

    def pick_bg_color(self):
        color = QColorDialog.getColor()
        if color.isValid():
            self.bg_color = color

    def generate_qr(self):
        text = self.input_field.text().strip()

        if not text:
            self.preview_label.setText("Enter something first")
            return

        # Dimensione scelta
        size_map = {
            "Small": 150,
            "Medium": 250,
            "Large": 300
        }
        size = size_map.get(self.size_combo.currentText(), 300)

        # Colori
        fill = self.qr_color.name()
        back = self.bg_color.name()

        # Genera QR
        pixmap = generate_qr_pixmap(text, size=size, fill_color=fill, back_color=back)

        # Mostra preview
        self.preview_label.setPixmap(pixmap)
    def save_qr(self):
        pixmap = self.preview_label.pixmap()
        
        if pixmap is None:
            self.preview_label.setText("Generate a QR first")
            return

        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Save QR Code",
            "pixqr.png",
            "PNG Files (*.png)"
        )

        if file_path:
            pixmap.save(file_path, "PNG")
    def copy_qr_file(self):
        pixmap = self.preview_label.pixmap()
        if pixmap is None:
            return

        # Creo file temporaneo
        temp_dir = tempfile.gettempdir()
        temp_file = os.path.join(temp_dir, "pixqr_temp.png")
        pixmap.save(temp_file, "PNG")

        # Copio percorso/file nella clipboard (su Mac funziona come file)
        clipboard = QApplication.clipboard()
        clipboard.setText(temp_file)  # Word non incolla direttamente immagine