class OCRProcessor:
    def __init__(self, api_key):
        self.api_key = api_key
import requests

class OCRProcessor:
    def __init__(self, api_key):
        self.api_key = api_key
        self.url = "https://api.ocr.space/parse/image"
from image_processor import ImageProcessor

class OCRProcessor:
    def __init__(self, api_key):
        self.api_key = api_key
        self.url = "https://api.ocr.space/parse/image"
        self.processor = ImageProcessor()
    def extract_text(self, image_file):
        processed = self.processor.preprocess(image_file)

        payload = {
            'apikey': self.api_key,
            'language': 'eng'
        }

        files = {
            'file': ('receipt.jpg', processed, 'image/jpeg')
        }

        response = requests.post(self.url, files=files, data=payload)
        result = response.json()
        return result['ParsedResults'][0]['ParsedText']
   
        result = response.json()

        try:
            return result['ParsedResults'][0]['ParsedText']
        except:
            return ""