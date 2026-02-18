import os
import sys
import logging
from dotenv import load_dotenv

from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

# Add project root to sys.path to fix ModuleNotFoundError when running directly
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()

# Verify API Key
api_key = os.getenv("GROQ_API_KEY")
if api_key:
    logger.info("GROQ_API_KEY found in environment.")
else:
    logger.warning("GROQ_API_KEY NOT found in environment.")

from fastapi import FastAPI
from app.routers import parser

app = FastAPI(
    title="Resume Parser API",
    description="API to parse resumes and extract structured data using AI.",
    version="1.0.0"
)

app.include_router(parser.router, prefix="/api/v1", tags=["Parser"])

# Mount frontend directory
app.mount("/static", StaticFiles(directory="frontend"), name="static")

@app.get("/")
async def read_index():
    return FileResponse("frontend/index.html")

# Serve other static files (like css/js) from root if needed, 
# but usually it's better to keep them in static folder. 
# However, since index.html references "style.css" relative, 
# we need to expose the frontend folder content at root level or fix html.
# Simplest approach for this structure:
app.mount("/", StaticFiles(directory="frontend", html=True), name="frontend")

if __name__ == "__main__":
    import uvicorn
    print("\n\n\033[92m Access the Web UI at: http://localhost:8000 \033[0m\n\n")
    # Using 127.0.0.1 instead of 0.0.0.0 ensures the link is clickable in most terminals
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)
