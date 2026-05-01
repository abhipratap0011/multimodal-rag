import os
import PyPDF2
import pandas as pd
from PIL import Image
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

def extract_text_from_pdf(file):
    """Extract text from PDF file"""
    text = ""
    pdf_reader = PyPDF2.PdfReader(file)
    for page_num, page in enumerate(pdf_reader.pages):
        text += f"\n--- Page {page_num + 1} ---\n"
        text += page.extract_text() or ""
    return text

def extract_text_from_image(file):
    """Extract text from image using Gemini Vision"""
    model = genai.GenerativeModel('gemini-1.5-flash')
    image = Image.open(file)
    response = model.generate_content([
        "Extract all text and describe all visual content, tables, charts and diagrams from this image in detail.",
        image
    ])
    return response.text

def extract_text_from_csv(file):
    """Extract text from CSV/Excel file"""
    try:
        df = pd.read_csv(file)
    except:
        df = pd.read_excel(file)
    
    summary = f"Dataset with {len(df)} rows and {len(df.columns)} columns.\n"
    summary += f"Columns: {', '.join(df.columns.tolist())}\n\n"
    summary += "Data Preview:\n"
    summary += df.head(20).to_string()
    summary += "\n\nStatistical Summary:\n"
    summary += df.describe().to_string()
    return summary

def process_uploaded_file(uploaded_file):
    """Process any uploaded file and return extracted text"""
    file_type = uploaded_file.name.split('.')[-1].lower()
    
    if file_type == 'pdf':
        return extract_text_from_pdf(uploaded_file), "pdf"
    elif file_type in ['png', 'jpg', 'jpeg', 'gif', 'bmp']:
        return extract_text_from_image(uploaded_file), "image"
    elif file_type in ['csv']:
        return extract_text_from_csv(uploaded_file), "csv"
    elif file_type in ['xlsx', 'xls']:
        return extract_text_from_csv(uploaded_file), "excel"
    else:
        return uploaded_file.read().decode('utf-8'), "text"