from PIL import Image

img = Image.open("album_art.jpg")

print("Width :", img.width)
print("Height:", img.height)