from PIL import Image
import pillow_heif

pillow_heif.register_heif_opener()

# Test with an HEIC file (replace with a valid HEIC file path on your system)
heif_image = Image.open('C:/Users/lenovo/Downloads/childrens-show-theater.heic')
heif_image.show() 