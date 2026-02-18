import os
import json
import logging
from groq import Groq
from app.models import ResumeData

logger = logging.getLogger(__name__)

# Initialize Groq client
# Ensure GROQ_API_KEY is set in environment variables
client = None

def get_groq_client():
    global client
    if client is None:
        api_key = os.getenv("GROQ_API_KEY")
        if not api_key:
            raise ValueError("GROQ_API_KEY environment variable is not set")
        client = Groq(api_key=api_key)
    return client

def parse_resume_with_llm(resume_text: str) -> ResumeData:
    """
    Sends the resume text to Groq LLM and parses the response into ResumeData model.
    """
    client = get_groq_client()
    
    system_prompt = """
    You are an expert resume parser. Your job is to extract structured data from the provided resume text.
    Return ONLY a valid JSON object matching the following structure. Do not include any explanation or markdown formatting like ```json.
    
    Structure:
    {
      "full_name": "string",
      "email": "string",
      "phone": "string",
      "linkedin_url": "string",
      "summary": "string",
      "skills": ["string"],
      "experience": [
        {
          "title": "string",
          "company": "string",
          "duration": "string",
          "description": "string"
        }
      ],
      "education": [
        {
          "degree": "string",
          "institution": "string",
          "year": "string"
        }
      ],
      "projects": [
        {
            "name": "string",
            "description": "string",
            "technologies": ["string"]
        }
      ]
    }
    """
    
    try:
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",  # Using the latest available Llama 3.3 model
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"Resume Text:\n{resume_text}"}
            ],
            temperature=0,
            response_format={"type": "json_object"} # Force JSON mode if supported or just rely on prompt
        )
        
        response_content = completion.choices[0].message.content
        logger.info("LLM Response received")
        
        # Parse JSON
        data = json.loads(response_content)
        return ResumeData(**data)
        
    except Exception as e:
        logger.error(f"LLM Parsing failed: {str(e)}")
        raise e
