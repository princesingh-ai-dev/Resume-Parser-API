# AI-Powered Resume Parser API

A production-ready API and Web Application built with FastAPI that extracts structured data from resumes (PDFs) using PyMuPDF, Tesseract OCR, and Groq LLM.

![UI Preview](https://via.placeholder.com/800x400?text=Resume+Parser+UI+Preview) 
*(Replace with actual screenshot after running)*

## Features

- **Premium Web UI**: Modern, glassmorphism-styled interface for easy uploads.
- **PDF Text Extraction**: Efficiently extracts text from digital PDFs.
- **OCR Support**: Handles scanned resumes using Tesseract OCR.
- **AI Parsing**: Uses **Groq (Llama 3.3)** to intelligently structure data into JSON.
- **JSON Output**: Returns strict Pydantic-validated JSON containing:
    - Personal Information
    - Skills being Extracted
    - Education History
    - Work Experience
    - Projects
- **Batch Processing**: API endpoint to process multiple resumes at once.

## Tech Stack

- **Backend**: FastAPI, Uvicorn, Python 3.10+
- **AI/LLM**: Groq API (Llama 3.3 70B Versatile)
- **PDF Handling**: PyMuPDF (fitz)
- **OCR**: Tesseract (via pytesseract)
- **Frontend**: Vanilla JS, CSS3 (Glassmorphism), HTML5

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/yourusername/resume-parser-api.git
    cd resume-parser-api
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv .venv
    # Windows
    .venv\Scripts\activate
    # Mac/Linux
    source .venv/bin/activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Install Tesseract OCR:**
    - **Windows**: [Download Installer](https://github.com/UB-Mannheim/tesseract/wiki) (Add to PATH)
    - **Linux**: `sudo apt-get install tesseract-ocr`
    - **Mac**: `brew install tesseract`

## Configuration

1.  Create a `.env` file in the root directory (copy from `.env.example`):
    ```bash
    cp .env.example .env
    ```

2.  Add your **Groq API Key** to `.env`:
    ```env
    GROQ_API_KEY=your_groq_api_key_here
    ```

## Usage

### Run the Application
You can run the server using Python directly:

```bash
python app/main.py
```

The server will start at `http://0.0.0.0:8000`.

### Use the Web Interface
Open your browser and visit:  
**[http://localhost:8000](http://localhost:8000)**

1.  Drag and drop a resume PDF.
2.  Wait for the AI analysis.
3.  View the structured profile and download the JSON.

### API Endpoints

- **`POST /api/v1/parse`**: Upload a single PDF file.
- **`POST /api/v1/parse/batch`**: Upload multiple PDF files.

**Example cURL:**
```bash
curl -X POST "http://localhost:8000/api/v1/parse" \
     -H "accept: application/json" \
     -H "Content-Type: multipart/form-data" \
     -F "file=@/path/to/resume.pdf"
```

## Testing

Run the integration test to verify everything is working:

```bash
python create_test_pdf.py   # Generates a sample PDF
python integration_test.py  # Tests the API with the sample PDF
```

## Deployment

### Docker
Build and run the container:
```bash
docker build -t resume-parser .
docker run -p 8000:8000 --env-file .env resume-parser
```

### Render.com
Use the provided `render.yaml` blueprint for automatic deployment.
