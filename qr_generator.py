"""
AI QR Code Generator
Author: 
Organization: 
Date: 2025-09-04

Description:
------------
This program generates a QR code when the user inputs a URL.
The generated QR code is saved as an image file and displayed.

Requirements:
-------------
- Python 3.x
- qrcode library
- pillow library (installed automatically with qrcode)

Usage:
------
$ python qr_generator.py
"""

import qrcode

def generate_qr(url: str, filename: str = "qr_code.png"):
    """
    Generates a QR code for the given URL.

    Parameters:
    -----------
    url : str
        The URL to encode in the QR code.
    filename : str
        The output filename for the generated QR code image.
    """

    # Create QR code instance
    qr = qrcode.QRCode(
        version=1,  # QR code size (1 = smallest, 40 = largest)
        error_correction=qrcode.constants.ERROR_CORRECT_H,  # High error correction
        box_size=10,  # Size of each box in pixels
        border=4,  # Border thickness (minimum = 4)
    )

    # Add data (URL) to the QR code
    qr.add_data(url)
    qr.make(fit=True)

    # Generate the QR code image
    img = qr.make_image(fill_color="black", back_color="white")

    # Save image
    img.save(filename)
    print(f"✅ QR Code generated and saved as {filename}")

    # Optional: show the image
    img.show()

if __name__ == "__main__":
    print("=== AI QR Code Generator ===")
    user_url = input("Enter the URL to generate QR Code: ")
    generate_qr(user_url)
