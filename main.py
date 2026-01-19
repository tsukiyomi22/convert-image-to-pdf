import os
from PIL import Image
from fpdf import FPDF

def image_to_pdf(image_path: str, pdf_path: str) -> None:
    """
    Converts an image to a PDF.

    Args:
        image_path (str): The path to the image file.
        pdf_path (str): The path where the PDF will be saved.

    Raises:
        FileNotFoundError: If the image file does not exist.
        Exception: Any other exception that may occur during conversion.
    """
    try:
        # Open the image file
        with Image.open(image_path) as img:
            # Create a new PDF object
            pdf = FPDF()

            # Add a page to the PDF
            pdf.add_page()

            # Set the position of the image on the page
            x, y = 0, 100

            # Loop over each frame in the image
            for i, pixel in enumerate(img.getdata()):
                # Get the RGB values of the current pixel
                r, g, b = pixel

                # Add a rectangle to the PDF with the RGB value of the pixel
                pdf.set_font("Arial", size=10)
                pdf.cell(50, 5, fill=(r/255, g/255, b/255), align='C')

            # Save the PDF
            pdf.output(pdf_path)

    except FileNotFoundError:
        print(f"Error: The image file '{image_path}' does not exist.")
    except Exception as e:
        print(f"An error occurred during conversion: {e}")


if __name__ == "__main__":
    # Example usage
    image_to_pdf("input.jpg", "output.pdf")