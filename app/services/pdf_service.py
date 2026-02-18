import fitz  # PyMuPDF
import pytesseract
from PIL import Image
import io
import logging

logger = logging.getLogger(__name__)

def extract_text_from_pdf(file_content: bytes) -> str:
    """
    Extracts text from a PDF file. 
    Uses PyMuPDF for digital PDFs and Tesseract OCR for scanned documents.
    """
    doc = fitz.open(stream=file_content, filetype="pdf")
    text = ""
    
    for page_num in range(len(doc)):
        page = doc.load_page(page_num)
        page_text = page.get_text()
        
        # Simple heuristic: if page text is very short, it might be an image/scanned page
        if len(page_text.strip()) < 50:
            logger.info(f"Page {page_num} seems scanned, attempting OCR...")
            try:
                pix = page.get_pixmap()
                img_data = pix.tobytes("png")
                img = Image.open(io.BytesIO(img_data))
                ocr_text = pytesseract.image_to_string(img)
                text += ocr_text + "\n"
            except Exception as e:
                logger.error(f"OCR failed for page {page_num}: {str(e)}")
                # wrapper to handle if tesseract is not installed/found
                text += "[OCR Failed for this page]\n"
        else:
            text += page_text + "\n"
            
    return text
