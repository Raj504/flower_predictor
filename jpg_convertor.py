import os
from tkinter import filedialog, Tk
from PIL import Image
import pillow_heif

def convert_heic_to_jpg(heic_file):
    # Open the HEIC file using Pillow's Image.open
    heif_image = Image.open(heic_file)
    # Convert to JPG
    jpg_file = os.path.splitext(heic_file)[0] + '.jpg'
    heif_image.save(jpg_file, format="JPEG")
    print(f"Converted {heic_file} to {jpg_file}")

def select_files():
    # Open file dialog to select up to 10 HEIC files
    Tk().withdraw()  # Hide the root Tk window
    files = filedialog.askopenfilenames(
        title="Select HEIC images", 
        filetypes=[("HEIC files", "*.heic")],
        initialdir=os.getcwd()
    )
    
    if len(files) == 0:
        print("No files selected.")
        return
    if len(files) > 10:
        print("You can only select up to 10 files.")
        return
    
    for file in files:
        convert_heic_to_jpg(file)

if __name__ == "__main__":
    select_files()
