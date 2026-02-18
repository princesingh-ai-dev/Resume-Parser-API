import requests
import sys

def test_integration():
    url = "http://localhost:8000/api/v1/parse"
    file_path = "sample_resume.pdf"
    
    print(f"Sending request to {url} with {file_path}...")
    try:
        with open(file_path, "rb") as f:
            files = {"file": (file_path, f, "application/pdf")}
            response = requests.post(url, files=files)
        
        print(f"Response Status Code: {response.status_code}")
        if response.status_code == 200:
            print("Success! JSON Response:")
            print(response.json())
        else:
            print("Failed.")
            print(response.text)
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_integration()
