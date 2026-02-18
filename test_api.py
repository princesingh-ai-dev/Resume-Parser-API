from fastapi.testclient import TestClient
from unittest.mock import patch
import sys
import os

# Add the project root to sys.path
sys.path.append(os.getcwd())

from app.main import app
from app.models import ResumeData

client = TestClient(app)

def test_health_check():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"status": "ok", "message": "Resume Parser API is running"}

@patch("app.routers.parser.extract_text_from_pdf")
@patch("app.routers.parser.parse_resume_with_llm")
def test_parse_resume(mock_llm, mock_extract):
    """
    Test the /parse endpoint with mocked services.
    """
    # Mock return values
    mock_extract.return_value = "Sample Resume Content"
    mock_llm.return_value = ResumeData(
        full_name="John Doe",
        email="john.doe@example.com",
        skills=["Python", "FastAPI", "AI"],
        summary="Experienced developer"
    )
    
    # Create a dummy file upload
    files = {"file": ("test_resume.pdf", b"%PDF-1.4...", "application/pdf")}
    
    response = client.post("/api/v1/parse", files=files)
    
    # Assertions
    assert response.status_code == 200
    data = response.json()
    assert data["full_name"] == "John Doe"
    assert "Python" in data["skills"]
    assert data["email"] == "john.doe@example.com"
    
def test_parse_invalid_file():
    files = {"file": ("test.txt", b"text content", "text/plain")}
    response = client.post("/api/v1/parse", files=files)
    assert response.status_code == 400

if __name__ == "__main__":
    # Manually run tests if not using pytest
    try:
        test_health_check()
        test_parse_resume()
        test_parse_invalid_file()
        print("All tests passed successfully!")
    except AssertionError as e:
        print(f"Test failed: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")
