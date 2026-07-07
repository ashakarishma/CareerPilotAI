from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def generate_pdf(score, rating, matched, missing):

    doc = SimpleDocTemplate("CareerPilotAI_Report.pdf")

    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>CareerPilotAI Report</b>", styles["Title"]))

    story.append(Paragraph(f"ATS Score : {score}%", styles["Normal"]))

    story.append(Paragraph(f"Resume Rating : {rating}", styles["Normal"]))

    story.append(Paragraph("<b>Matching Skills</b>", styles["Heading2"]))

    for skill in matched:
        story.append(Paragraph(skill, styles["Normal"]))

    story.append(Paragraph("<b>Missing Skills</b>", styles["Heading2"]))

    for skill in missing:
        story.append(Paragraph(skill, styles["Normal"]))

    doc.build(story)