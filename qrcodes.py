import os, qrcode

print("hahahhahahahahahhhahahhaha insert evil laugh here!!!!")

def generate_qr(data, filename):
    # Create a QR Code instance
    qr = qrcode.QRCode(
        version=1,  # Controls the size (1 is smallest, 40 is largest)
        error_correction=qrcode.constants.ERROR_CORRECT_L, # L = 7% error correction
        box_size=10, # Size of each box in pixels
        border=4,    # Thickness of the border (minimum is 4)
    )
    
    # Add data to the instance
    qr.add_data(data)
    qr.make(fit=True)

    # Create an image from the QR Code instance
    img = qr.make_image(fill_color="black", back_color="white")

    # Save the image
    img.save(filename)
    print(f"Success! QR code saved as {filename}")
    os.startfile(filename)  # Open the generated QR code image

# --- Usage ---
website_url = input('Enter the website URL to encode in QR code: ')
generate_qr(website_url, "my_qr_code.png")
print ("Hello World!")





# To run this code, ensure you have the 'qrcode' library installed.
