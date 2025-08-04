import PyPDF2
import os
import tkinter as tk
from tkinter import filedialog

# Set up the GUI root (no window will appear)
root = tk.Tk()
root.withdraw()  # Hide the main tkinter window

# Ask user to select a PDF file
input_pdf_path = filedialog.askopenfilename(
    title="Select a PDF File",
    filetypes=[("PDF files", "*.pdf")]
)

if not input_pdf_path:
    print("❌ No file selected.")
else:
    try:
        with open(input_pdf_path, "rb") as file:
            reader = PyPDF2.PdfReader(file)
            total_pages = len(reader.pages)

            # Output files in the same directory as the source PDF
            base_name = os.path.splitext(os.path.basename(input_pdf_path))[0]
            output_dir = os.path.dirname(input_pdf_path)

            for i in range(total_pages):
                writer = PyPDF2.PdfWriter()
                writer.add_page(reader.pages[i])

                output_filename = os.path.join(output_dir, f"{base_name}_page_{i + 1}.pdf")

                with open(output_filename, "wb") as output_file:
                    writer.write(output_file)

                print(f"✅ Saved: {output_filename}")
    except Exception as e:
        print(f"❌ Error: {e}")
