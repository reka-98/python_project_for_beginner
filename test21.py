import qrcode as qr

link = "https://github.com/reka-98?tab=repositories"

qr.make(link).save("my_qr.png")
