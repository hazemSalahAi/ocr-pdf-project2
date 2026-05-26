import streamlit as st
import warnings
warnings.filterwarnings("ignore")

import fitz
import easyocr
from PIL import Image
import io
import numpy as np
import tempfile

st.title("PDF OCR App")

st.write("Upload PDF and extract text using AI OCR")

uploaded_file = st.file_uploader("Upload PDF", type=["pdf"])

if uploaded_file is not None:

   
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(uploaded_file.read())
        pdf_path = tmp.name

    st.info("Processing PDF...")

    # OCR Reader
    reader = easyocr.Reader(['en'])

    # PDF
    pdf = fitz.open(pdf_path)

    all_text = ""

    for page_num in range(len(pdf)):

        page = pdf[page_num]

        pix = page.get_pixmap()

        img_bytes = pix.tobytes("png")

        img = Image.open(io.BytesIO(img_bytes))

        result = reader.readtext(np.array(img))

        for item in result:
            all_text += item[1] + "\n"

    st.success("Done!")

    st.text_area("Extracted Text", all_text, height=400)

    st.download_button(
        "Download Text",
        all_text,
        file_name="output.txt"
    )