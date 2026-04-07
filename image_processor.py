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