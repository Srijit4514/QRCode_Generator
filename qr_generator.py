import qrcode

url = input("Enter your URL here: ").strip()

file_location = "H:\\Python\\fun_project\\qrcode.png"

qr = qrcode.QRCode()
qr.add_data(url)

img = qr.make_image()
img.save(file_location)
