
import os
import streamlit as st

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PDF_DIR = os.path.join(BASE_DIR, "uploaded_pdfs")


def process_pdf(pdf):
    os.makedirs(PDF_DIR, exist_ok=True)

    file_path = os.path.join(PDF_DIR, pdf.name)

    with open(file_path, "wb") as f:
        f.write(pdf.getvalue())


def get_uploaded_pdfs():
    if not os.path.exists(PDF_DIR):
        return []

    return [
        f for f in os.listdir(PDF_DIR)
        if f.lower().endswith(".pdf")
    ]


def show_rag():
    st.title("📚 PDF Learning Assistant")
    st.write("Upload and manage your study PDFs.")

    uploaded_files = st.file_uploader(
        "Choose PDF files",
        type=["pdf"],
        accept_multiple_files=True
    )

    if st.button("Upload PDFs"):
        if not uploaded_files:
            st.warning("Please select PDF files first.")
        else:
            for pdf in uploaded_files:
                process_pdf(pdf)

            st.success("PDFs uploaded successfully!")
            st.rerun()

    st.divider()
    st.subheader("📂 Your Uploaded PDFs")

    files = get_uploaded_pdfs()

    if files:
        st.success(f"Total PDFs: {len(files)}")

        for filename in files:
            st.write("📄", filename)

            file_path = os.path.join(PDF_DIR, filename)

            with open(file_path, "rb") as f:
                pdf_data = f.read()

            st.download_button(
                "Download PDF",
                data=pdf_data,
                file_name=filename,
                mime="application/pdf",
                key="download_" + filename
            )

            if st.button("Delete", key="delete_" + filename):
                os.remove(file_path)
                st.rerun()
    else:
        st.info("No PDFs uploaded yet.")
