#reqd modules: qrcode, pillow
#importing libraries/modules
import qrcode

# input data to generate qr
data = input("Enter the data to generate QR Code: ").strip()
# output filename for qr
img = input("Enter the filename for the output QR Code: ").strip() + '.png'

# initialising qrcode object
qr = qrcode.QRCode(
    version = 1,
    box_size=10,
    border=4
)

# making qr
qr.add_data(data)
qr.make(fit=True)

image = qr.make_image(fill_color="black", back_color="white") # generating output qr

image.save(img) # saving qr image