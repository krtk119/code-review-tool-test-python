import os


def convert_uploaded_file(filename):
    os.system(f"convert {filename} {filename}.pdf")
    return f"{filename}.pdf"
