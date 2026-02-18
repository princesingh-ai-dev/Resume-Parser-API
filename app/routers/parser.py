from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import List
from app.services.pdf_service import extract_text_from_pdf
from app.services.llm_service import parse_resume_with_llm
from app.models import ResumeData
import logging

router = APIRouter()
logger = logging.getLogger(__name__)

@router.post("/parse", response_model=ResumeData)
async def parse_resume(file: UploadFile = File(...)):
    """
    Upload a single resume PDF and get structured JSON data.
    """
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Invalid file type. Only PDF allowed.")
    
    try:
        content = await file.read()
        logger.info(f"Processing file: {file.filename}")
        
        text = extract_text_from_pdf(content)
        
        if not text.strip():
            raise HTTPException(status_code=400, detail="Could not extract text from PDF. The file might be empty or corrupted.")
            
        data = parse_resume_with_llm(text)
        return data
        
    except Exception as e:
        logger.error(f"Error processing file {file.filename}: {str(e)}")
        raise HTTPException(status_code=500, detail=f"An error occurred: {str(e)}")

@router.post("/parse/batch", response_model=List[ResumeData])
async def parse_resumes_batch(files: List[UploadFile] = File(...)):
    """
    Upload multiple resume PDFs and get a list of structured JSON data.
    """
    results = []
    for file in files:
        if file.content_type == "application/pdf":
            try:
                content = await file.read()
                text = extract_text_from_pdf(content)
                if text.strip():
                    data = parse_resume_with_llm(text)
                    results.append(data)
            except Exception as e:
                logger.error(f"Failed to process {file.filename}: {str(e)}")
                # We continue processing other files even if one fails
                continue
    return results
