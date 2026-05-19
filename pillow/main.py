from PIL import Image

im_file = "pillow/test_receipt.jpeg"

im = Image.open(im_file)

im.show()
