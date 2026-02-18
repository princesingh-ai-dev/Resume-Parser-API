from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter

def create_resume_pdf(filename):
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter
    
    # Header
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 50, "John Doe")
    c.setFont("Helvetica", 12)
    c.drawString(50, height - 70, "john.doe@example.com | (555) 123-4567 | linkedin.com/in/johndoe")
    
    # Summary
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, height - 100, "Summary")
    c.setFont("Helvetica", 12)
    c.drawString(50, height - 120, "Experienced software engineer with a focus on backend development and AI integration.")
    
    # Experience
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, height - 150, "Experience")
    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, height - 170, "Senior Developer - Tech Corp")
    c.setFont("Helvetica", 12)
    c.drawString(50, height - 185, "Jan 2020 - Present")
    c.drawString(70, height - 200, "- Led a team of 5 developers to build a scalable microservices architecture.")
    c.drawString(70, height - 215, "- Optimized database queries reducing load by 40%.")
    
    # Skills
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, height - 245, "Skills")
    c.setFont("Helvetica", 12)
    c.drawString(50, height - 265, "Python, FastAPI, Docker, Kubernetes, SQL, NoSQL")
    
    # Education
    c.setFont("Helvetica-Bold", 14)
    c.drawString(50, height - 295, "Education")
    c.setFont("Helvetica", 12)
    c.drawString(50, height - 315, "B.S. Computer Science - University of Technology, 2019")
    
    c.save()

if __name__ == "__main__":
    create_resume_pdf("sample_resume.pdf")
    print("Created sample_resume.pdf")
