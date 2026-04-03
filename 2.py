import qrcode
qr = qrcode.QRCode(version=1, box_size=10, border=2)
data = "https://www.dgconsultoriasst.com/"
qr.add_data(data)
qr.make(data)
qr.make(fit=True)
img = qr.make_image(fill_color="black", back_color="white")

img.save("matrix9.png")


