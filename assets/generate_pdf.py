import os
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

def generate_resume():
    assets_dir = os.path.dirname(__file__)
    pdf_path = os.path.join(assets_dir, "resume.pdf")
    
    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )

    styles = getSampleStyleSheet()
    
    # Color system matching the uploaded resume style
    primary_color = colors.HexColor("#000000")
    text_dark = colors.HexColor("#1A1A1A")
    link_color = colors.HexColor("#1D4ED8")
    
    title_style = ParagraphStyle(
        'Name',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=20,
        leading=24,
        textColor=primary_color,
        spaceAfter=4,
        alignment=0 # Left aligned
    )
    
    contact_style = ParagraphStyle(
        'Contact',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9.5,
        leading=13,
        textColor=text_dark,
        spaceAfter=10,
        alignment=0
    )
    
    section_title_style = ParagraphStyle(
        'SectionHeader',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=11,
        leading=14,
        textColor=primary_color,
        spaceBefore=8,
        spaceAfter=4,
        keepWithNext=True
    )
    
    body_style = ParagraphStyle(
        'Body',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=12,
        textColor=text_dark
    )
    
    body_bold = ParagraphStyle(
        'BodyBold',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=9,
        leading=12,
        textColor=text_dark
    )
    
    bullet_style = ParagraphStyle(
        'Bullet',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=12,
        textColor=text_dark,
        leftIndent=15,
        firstLineIndent=-10,
        spaceAfter=2
    )

    story = []

    # Header section
    story.append(Paragraph("SELVA PRAVEEN C", title_style))
    story.append(Paragraph(
        "+91 6381366289 &bull; selvapraveenchellamuthu@gmail.com &bull; Coimbatore, India<br/>"
        f'<a href="https://github.com/selva5067" color="{link_color.hexval()}">GitHub</a> &bull; '
        f'<a href="https://www.linkedin.com/in/selva-praveen-9547962a0/" color="{link_color.hexval()}">LinkedIn</a> &bull; '
        f'<a href="https://selva5067.github.io/portfolio" color="{link_color.hexval()}">Portfolio</a>',
        contact_style
    ))

    def add_section_divider():
        divider = Table([['']], colWidths=[540], rowHeights=[1])
        divider.setStyle(TableStyle([
            ('LINEABOVE', (0,0), (-1,-1), 1, colors.HexColor("#000000")),
            ('BOTTOMPADDING', (0,0), (-1,-1), 0),
            ('TOPPADDING', (0,0), (-1,-1), 0),
        ]))
        return divider

    # 1. Professional Summary
    story.append(add_section_divider())
    story.append(Paragraph("PROFESSIONAL SUMMARY", section_title_style))
    story.append(Paragraph(
        "Final-year B.E. student in Artificial Intelligence and Data Science having 90% aggregate (zero arrears) "
        "with strong skills in <b>web development (HTML, CSS, JavaScript, React.js, Node.js, Express.js, MongoDB)</b> "
        "and a solid foundation in <b>Python, Java, SQL, and OOP concepts</b>. Experienced in building responsive UIs, "
        "RESTful APIs, and deploying cloud applications. Quick learner with strong problem-solving and communication skills, "
        "eager to contribute to scalable software solutions in AI-enabled environments.",
        body_style
    ))
    story.append(Spacer(1, 6))

    # 2. Core Competencies
    story.append(add_section_divider())
    story.append(Paragraph("CORE COMPETENCIES", section_title_style))
    competencies = [
        ("Web & Frontend", "HTML5, CSS3, JavaScript (ES6+), React.js, Redux, Responsive Web Design, Bootstrap"),
        ("Backend & APIs", "Node.js, Express.js, RESTful API Design, JWT Auth, Middleware Development, Socket.io"),
        ("Database Management", "MongoDB (Mongoose ODM), SQL, Database Schema Design, Query"),
        ("Languages & Tools", "JavaScript, Python, Core Java | Git, GitHub, Vercel, Netlify, Render, Postman, VS Code"),
        ("Professional Practices", "Problem Solving, Agile Collaboration, Teamwork, Communication")
    ]
    comp_table_data = []
    for category, items in competencies:
        comp_table_data.append([
            Paragraph(f"&bull; <b>{category}</b>", body_style),
            Paragraph(f": {items}", body_style)
        ])
    comp_table = Table(comp_table_data, colWidths=[160, 380])
    comp_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ('TOPPADDING', (0,0), (-1,-1), 1),
        ('BOTTOMPADDING', (0,0), (-1,-1), 1),
    ]))
    story.append(comp_table)
    story.append(Spacer(1, 6))

    # 3. Experience
    story.append(add_section_divider())
    story.append(Paragraph("EXPERIENCE", section_title_style))
    story.append(Paragraph("&bull; <b>Internship Full Stack Development</b>, Sri Lakshmi Technology, Chennai - <i>Completed</i>", bullet_style))
    story.append(Paragraph("&bull; <b>Internship Data Analytics</b>, New Technologies - <i>Completed</i>", bullet_style))
    story.append(Spacer(1, 6))

    # 4. Project Experience
    story.append(add_section_divider())
    story.append(Paragraph("PROJECT EXPERIENCE", section_title_style))
    
    # Project 1: Vehicle Maintenance Tracker
    story.append(Paragraph(
        "<b>Vehicle Maintenance Tracker</b> &mdash; <i>React.js , Node.js, Express.js, MongoDB</i> "
        f'- <a href="https://github.com/selva5067" color="{link_color.hexval()}">source</a> '
        f'<a href="https://github.com/selva5067" color="{link_color.hexval()}">live</a>',
        body_style
    ))
    story.append(Paragraph("&bull; Built an app to track vehicle service history and expenses.", bullet_style))
    story.append(Paragraph("&bull; Added automated service reminders and support for tracking multiple vehicles.", bullet_style))
    story.append(Spacer(1, 4))

    # Project 2: Real-Time Social Media Application
    story.append(Paragraph(
        "<b>Real-Time Social Media Application</b> &mdash; <i>MongoDB , Express.js, React 18 (Vite), Node.js</i> "
        f'- <a href="https://github.com/selva5067" color="{link_color.hexval()}">source</a> '
        f'<a href="https://github.com/selva5067" color="{link_color.hexval()}">live</a>',
        body_style
    ))
    story.append(Paragraph("&bull; Built a social media app with secure login, profile management, and post creation with images.", bullet_style))
    story.append(Paragraph("&bull; Added real-time chat and a commenting/liking system using Socket.io.", bullet_style))
    story.append(Spacer(1, 4))

    # Project 3: Full-Stack E-Commerce Platform
    story.append(Paragraph(
        "<b>Full-Stack E-Commerce Platform</b> &mdash; <i>React.js , Node.js, Express.js, MongoDB</i> "
        f'- <a href="https://github.com/selva5067/ecommerce" color="{link_color.hexval()}">source</a> '
        f'<a href="https://github.com/selva5067/ecommerce" color="{link_color.hexval()}">live</a>',
        body_style
    ))
    story.append(Paragraph("&bull; Built an online shopping platform with secure login, product management, and order processing.", bullet_style))
    story.append(Paragraph("&bull; Added product search, filtering, and a shopping cart for a smooth buying experience.", bullet_style))
    story.append(Spacer(1, 6))

    # 5. Education
    story.append(add_section_divider())
    story.append(Paragraph("EDUCATION", section_title_style))
    story.append(Paragraph("<b>Bachelor of Technology &mdash; Artificial Intelligence & Data Science</b>", body_style))
    story.append(Paragraph("&bull; RVS Institute of Technology, Coimbatore | 2023 &ndash; 2027 | 91% aggregate, no history of arrears", bullet_style))
    story.append(Spacer(1, 6))

    # 6. Certifications
    story.append(add_section_divider())
    story.append(Paragraph("CERTIFICATIONS", section_title_style))
    story.append(Paragraph(f'&bull; <b>MERN Stack Development</b> &mdash; <a href="https://drive.google.com/file/d/1GTuPKja8e_ggbnvKEf5YZPQWm4URuWMf/view" color="{link_color.hexval()}">Guvi</a>', bullet_style))
    story.append(Paragraph("&bull; <b>Web Development</b> &mdash; Corizo", bullet_style))
    story.append(Spacer(1, 6))

    # 7. Leadership & Extracurricular
    story.append(add_section_divider())
    story.append(Paragraph("LEADERSHIP & EXTRACURRICULAR", section_title_style))
    story.append(Paragraph("&bull; Vice President, Nexaura Association (2025&ndash;2026)", bullet_style))
    story.append(Paragraph("&bull; Coordinator, GreenPulse Club (2025&ndash;2026)", bullet_style))
    story.append(Paragraph("&bull; Representative, CyberRockz Association (2024&ndash;2025)", bullet_style))

    doc.build(story)
    print("PDF Resume generated successfully at:", pdf_path)

if __name__ == "__main__":
    generate_resume()
