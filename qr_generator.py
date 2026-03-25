# qr_generator.py
import qrcode
from PIL.ImageQt import ImageQt
from PySide6.QtGui import QPixmap


def generate_qr_pixmap(data, size=300, fill_color="black", back_color="white"):
    qr = qrcode.QRCode(
        version=None,
        box_size=10,
        border=4
    )

    qr.add_data(data)
    qr.make(fit=True)

    img = qr.make_image(fill_color=fill_color, back_color=back_color)

    # 🔥 FIX: converti in vera immagine PIL
    img = img.get_image()

    # Convert PIL → QPixmap
    qt_image = ImageQt(img)
    pixmap = QPixmap.fromImage(qt_image)

    return pixmap.scaled(size, size)

def generate_qr(self):
    text = self.input_field.text().strip()

    if not text:
        return  # niente warning, semplicemente non fa nulla

    size_map = {
        "Small": 150,
        "Medium": 250,
        "Large": 300
    }
    size = size_map.get(self.size_combo.currentText(), 300)

    fill = self.qr_color.name()
    back = self.bg_color.name()

    pixmap = generate_qr_pixmap(text, size=size, fill_color=fill, back_color=back)
    self.preview_label.setPixmap(pixmap)