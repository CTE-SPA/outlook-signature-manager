import hashlib
import pathlib
import sys
from PIL import Image

path = pathlib.Path(sys.argv[1])
data = path.read_bytes()
if not 0 < len(data) <= 10485760:
    raise ValueError("Invalid file size")
with Image.open(path) as image:
    if image.format != "PNG":
        raise ValueError("Invalid image format")
    width, height = image.size
    if not (1 <= width <= 10000 and 1 <= height <= 10000 and width * height <= 20000000):
        raise ValueError("Invalid image dimensions")
    if getattr(image, "n_frames", 1) != 1:
        raise ValueError("Animated PNG not supported")
    image.verify()
with Image.open(path) as image:
    image.load()
    alpha = image.convert("RGBA").getchannel("A")
    transparent = alpha.getextrema()[1] == 0
    active = not (width == 600 and height == 1 and transparent)
    if active and (height <= 1 or transparent):
        raise ValueError("Invalid active banner or OFF placeholder")
print("Width:", width)
print("Height:", height)
print("Bytes:", len(data))
print("SHA256:", hashlib.sha256(data).hexdigest())
print("Banner active:", active)
