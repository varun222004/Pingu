from PIL import Image

TARGET_WIDTH = 240
TARGET_HEIGHT = 320

img = Image.open("album_art.jpg")

# Original dimensions
width, height = img.size

# Crop square image into the correct aspect ratio first
target_ratio = TARGET_WIDTH / TARGET_HEIGHT
current_ratio = width / height

if current_ratio > target_ratio:
    # Too wide
    new_width = int(height * target_ratio)
    left = (width - new_width) // 2
    img = img.crop((left, 0, left + new_width, height))
else:
    # Too tall
    new_height = int(width / target_ratio)
    top = (height - new_height) // 2
    img = img.crop((0, top, width, top + new_height))

# Resize after cropping
img = img.resize((TARGET_WIDTH, TARGET_HEIGHT))

img.save("album_art_240x320.jpg")

print("Image cropped and resized successfully!")