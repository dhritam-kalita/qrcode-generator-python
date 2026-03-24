import qrcode # type: ignore

data = input("Enter the data to generate QR Code: ").strip()
img = input("Enter the filename for the output QR Code: ").strip() + '.png'

qr = qrcode.QRCode(
    version = 1,
    box_size=10,
    border=4
)

qr.add_data(data)
qr.make(fit=True)

image = qr.make_image(fill_color="black", back_color="white")

image.save(img)