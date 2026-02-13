import streamlit as st
from extractor.pdf_extractor import extract_text
from pathlib import Path

# Title
st.title("📄 PDF Text Extractor")

# Upload widget
uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])

if uploaded_file is not None:
    # Show file info
    st.write("**Filename:**", uploaded_file.name)
    st.write("**File size:**", uploaded_file.size, "bytes")

    # Optional: Save uploaded file to local folder
    save_folder = Path("uploads")
    save_folder.mkdir(parents=True, exist_ok=True)
    save_path = save_folder / uploaded_file.name

    with open(save_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    st.success(f"File saved to: {save_path}")

    # Extract text
    text = extract_text(save_path)

    # Display extracted text
    st.subheader("🔍 Extracted Text")
    st.text_area("Text Output", text, height=300)

    # Optional: Save text to .txt file
    text_output_folder = Path("outputs/extracted_texts")
    text_output_folder.mkdir(parents=True, exist_ok=True)
    text_file_path = text_output_folder / f"{uploaded_file.name}.txt"
    with open(text_file_path, "w", encoding="utf-8") as txt_file:
        txt_file.write(text)
    st.success(f"Extracted text saved at: {text_file_path}")
