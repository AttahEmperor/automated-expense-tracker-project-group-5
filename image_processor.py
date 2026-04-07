from PIL import Image
import io

class ImageProcessor:
    pass
class ImageProcessor:
    def preprocess(self, image_file):
        image = Image.open(image_file)
        return image
class ImageProcessor:
    def preprocess(self, image_file):
        image = Image.open(image_file)
        image = image.convert("L")
        return image
from PIL import Image, ImageEnhance

class ImageProcessor:
    def preprocess(self, image_file):
        image = Image.open(image_file)
        image = image.convert("L")

        enhancer = ImageEnhance.Contrast(image)
        image = enhancer.enhance(2)

        return image 

from PIL import Image, ImageFilter, ImageEnhance

class ImageProcessor:
    def preprocess(self, image_file):
        image = Image.open(image_file)
        image = image.convert("L")

        enhancer = ImageEnhance.Contrast(image)
        image = enhancer.enhance(2)

        image = image.filter(ImageFilter.SHARPEN)

        return image   
import io

class ImageProcessor:
    def preprocess(self, image_file):
        image = Image.open(image_file)
        image = image.convert("L")

        enhancer = ImageEnhance.Contrast(image)
        image = enhancer.enhance(2)

        image = image.filter(ImageFilter.SHARPEN)

        img_byte_arr = io.BytesIO()
        image.save(img_byte_arr, format='JPEG')

        return img_byte_arr.getvalue()