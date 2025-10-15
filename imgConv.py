import sys
from PIL import Image

def convert_tif_to_png(input_path, output_path):
    """
    Converts a TIF image to a PNG image.

    Args:
        input_path (str): The file path of the input TIF image.
        output_path (str): The file path to save the output PNG image.
    """
    try:
        # Open the TIFF image
        with Image.open(input_path) as img:
            print(f"Successfully opened {input_path}")
            # Save the image as a PNG
            img.save(output_path, 'PNG')
            print(f"Successfully saved {output_path}")
    except FileNotFoundError:
        print(f"Error: The file '{input_path}' was not found.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    # Ensure the user provides the correct number of command-line arguments
    if len(sys.argv) != 3:
        print("Usage: python imgConv.py <input_tif_file> <output_png_file>")
        sys.exit(1)

    input_file = sys.argv[1]
    output_file = sys.argv[2]
    
    convert_tif_to_png(input_file, output_file)
