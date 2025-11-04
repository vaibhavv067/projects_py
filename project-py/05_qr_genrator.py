import qrcode

data=input("Enter your text or url: ")
filename= input("Enter your file name: ")
qr=qrcode.QRCode(box_size= 10, border=5)
qr.add_data(data)
image=qr.make_image(fill_color="black", back_color="white")
image.save(filename)
print("QR code saved as{filename}")