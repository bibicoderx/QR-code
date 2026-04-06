import qrcode

data = "https://b001.io"

qr = qrcode.QRCode(
    version=1,
    error_correction=qrcode.constants.ERROR_CORRECT_H,
    box_size=10,
    border=4,
)

qr.add_data(data)
qr.make(fit=True)

img = qr.make_image(
    fill_color="#66FF99",   # neon arcade green
    back_color="#2E2A3B"    # dark purple-gray (not black)
)

img.save("arcade_qr.png")

print("Arcade-style QR code saved as arcade_qr.png")
