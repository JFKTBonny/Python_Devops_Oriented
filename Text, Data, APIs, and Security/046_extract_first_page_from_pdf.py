# Script: 046_extract_first_page_from_pdf.py

# pypdf is the maintained successor of PyPDF2
from pypdf import PdfReader, PdfWriter

if __name__ == "__main__":
    # Reading the input PDF file
    reader = PdfReader('example.pdf')

    # Creating a PdfWriter object to write the extracted pages
    writer = PdfWriter()

    # Adding the first page (page 0) from the reader to the writer
    writer.add_page(reader.pages[0])

    # Saving the output PDF with the extracted page
    with open('output.pdf', 'wb') as out_file:
        writer.write(out_file)
