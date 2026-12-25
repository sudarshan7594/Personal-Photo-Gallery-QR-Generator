import qrcode
import os
print("MY PHOTO GALLERY QR GENERATOR")
gallery_link = input("https://drive.google.com/drive/folders/1HZkV_PtLHrJCHU4a3SLGwU_R-0uLHauu?usp=sharing:")
qr = qrcode.make(gallery_link)
desktop = os.path.join(os.path.expanduser("~"),
"Desktop")
qr.save(os.path.join(desktop,
"My_Photo_Gallery_QR.png"))
print("Gallery QR CodeCreated Successfully!")

