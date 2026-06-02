from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet


def generate_report(
    percentage,
    readiness_score,
    career,
    skill_gaps,
    filename="placement_report.pdf"
):

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph("AI Career Navigator Report", styles["Title"])
    )

    content.append(Spacer(1, 12))

    content.append(
        Paragraph(
            f"Placement Probability: {percentage}%",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"Readiness Score: {readiness_score}%",
            styles["BodyText"]
        )
    )

    content.append(
        Paragraph(
            f"Recommended Career: {career}",
            styles["BodyText"]
        )
    )

    content.append(Spacer(1, 12))

    content.append(
        Paragraph(
            "Skill Gap Analysis",
            styles["Heading2"]
        )
    )

    for gap in skill_gaps:
        content.append(
            Paragraph(f"• {gap}", styles["BodyText"])
        )

    doc.build(content)

    return filename