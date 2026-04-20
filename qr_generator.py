import qrcode
data = input('Enter the text or URL here: ').strip()
filename = input('Enter the filename here: ').strip()

qr = qrcode.QRCode(box_size=10,border=4)
qr.add_data(data)
qr.make(fit=True)
img = qr.make_image(fill_color="black", back_color="white")
img.save(filename)
print(f'QR saved as {filename}')

import sys
print(sys.executable)
