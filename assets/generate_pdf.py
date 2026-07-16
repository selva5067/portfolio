import os
from reportlab.lib.pagesizes import letter
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors

def generate_resume():
    pdf_path = os.path.join(os.path.dirname(__file__), "resume.pdf")
    doc = SimpleDocTemplate(
        pdf_path,
        pagesize=letter,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )

    styles = getSampleStyleSheet()
    
    # Custom styles
    primary_color = colors.HexColor("#4F46E5") # Indigo
    text_dark = colors.HexColor("#1F2937") # Gray 800
    text_muted = colors.HexColor("#4B5563") # Gray 600
    
    title_style = ParagraphStyle(
        'Name',
        parent=styles['Heading1'],
        fontName='Helvetica-Bold',
        fontSize=24,
        leading=28,
        textColor=primary_color,
        spaceAfter=4,
        alignment=1 # Centered
    )
    
    subtitle_style = ParagraphStyle(
        'Subtitle',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=12,
        leading=14,
        textColor=text_muted,
        spaceAfter=8,
        alignment=1 # Centered
    )
    
    contact_style = ParagraphStyle(
        'Contact',
        parent=styles['Normal'],
        fontName='Helvetica',
        fontSize=9,
        leading=13,
        textColor=text_muted,
        spaceAfter=12,
        alignment=1 # Centered
    )
    
    h1_style = ParagraphStyle(
        'SectionHeader',
        parent=styles['Heading2'],
        fontName='Helvetica-Bold',
        fontSize=14,
        leading=16,
        textColor=primary_color,
        spaceBefore=10,
        spaceAfter=4,
        keepWithNext=True
    )
    
    body_bold = ParagraphStyle(
        'BodyBold',
        parent=styles['Normal'],
        fontName='Helvetica-Bold',
        fontSize=10,
        leading=12,
        textColor=text_dark
    )
    
    body_style = ParagraphStyle(
        'Body',
        parent=styles['Normal'],
        fontName='Helvetica',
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
        leftIndent=12,
        firstLineIndent=-12
    )

    story = []

    # Header
    story.append(Paragraph("Selva Praveen C", title_style))
    story.append(Paragraph("MERN Stack Developer & B.Tech Artificial Intelligence and Data Science Student", subtitle_style))
    story.append(Paragraph("<a href=\"mailto:selvapraveenchellamuthu@gmail.com\" color=\"#4F46E5\">selvapraveenchellamuthu@gmail.com</a>  •  +91 63813 66289<br/><a href=\"https://github.com/selva5067\" color=\"#4F46E5\">github.com/selva5067</a>  •  <a href=\"https://www.linkedin.com/in/selva-praveen-9547962a0/\" color=\"#4F46E5\">linkedin.com/in/selva-praveen-9547962a0</a>", contact_style))
    
    # Divider line using a table with a border
    divider = Table([['']], colWidths=[540], rowHeights=[1])
    divider.setStyle(TableStyle([
        ('LINEABOVE', (0,0), (-1,-1), 1, primary_color),
        ('BOTTOMPADDING', (0,0), (-1,-1), 0),
        ('TOPPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(divider)
    story.append(Spacer(1, 8))

    # Education
    story.append(Paragraph("Education", h1_style))
    edu_data = [
        [Paragraph("<b>Bachelor of Technology in Artificial Intelligence & Data Science</b>", body_bold), 
         Paragraph("<b>Expected Graduation: June 2027</b>", ParagraphStyle('RightText', parent=body_bold, alignment=2))],
        [Paragraph("RVS Institute of Technology — Coimbatore", body_style), 
         Paragraph("Coimbatore, Tamil Nadu", ParagraphStyle('RightText2', parent=body_style, alignment=2))]
    ]
    edu_table = Table(edu_data, colWidths=[380, 160])
    edu_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('TOPPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(edu_table)
    story.append(Spacer(1, 8))

    # Technical Skills
    story.append(Paragraph("Technical Skills", h1_style))
    skills_data = [
        [Paragraph("<b>Languages:</b>", body_bold), Paragraph("JavaScript (ES6+), TypeScript, Python, HTML5, CSS3, SQL", body_style)],
        [Paragraph("<b>Frontend:</b>", body_bold), Paragraph("React.js, Redux Toolkit, Next.js, Tailwind CSS, Responsive Design", body_style)],
        [Paragraph("<b>Backend & DB:</b>", body_bold), Paragraph("Node.js, Express.js, MongoDB, RESTful APIs, Mongoose ORM, GraphQL", body_style)],
        [Paragraph("<b>AI / DS Tools:</b>", body_bold), Paragraph("Pandas, NumPy, Scikit-Learn, TensorFlow, Jupyter, Data Aggregation", body_style)],
        [Paragraph("<b>Tools / DevOps:</b>", body_bold), Paragraph("Git, GitHub, Docker, Postman, Vercel, Render, CI/CD pipelines", body_style)],
    ]
    skills_table = Table(skills_data, colWidths=[100, 440])
    skills_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('TOPPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(skills_table)
    story.append(Spacer(1, 8))

    # Projects
    story.append(Paragraph("Key Projects", h1_style))
    
    # Project 1
    proj_title_data = [
        [Paragraph("<b><a href=\"https://github.com/selva5067/devsync\" color=\"#4F46E5\">DevSync — Real-time Collaborative Code Workspace</a></b>", body_bold), 
         Paragraph("React, Node.js, Express, MongoDB, Socket.io", ParagraphStyle('RightTextBold', parent=body_style, fontName='Helvetica-Oblique', alignment=2))]
    ]
    proj_title_table = Table(proj_title_data, colWidths=[340, 200])
    proj_title_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('TOPPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(proj_title_table)
    story.append(Paragraph("• Engineered a real-time collaborative code editor supporting multi-user editing with OT (Operational Transformation).", bullet_style))
    story.append(Paragraph("• Configured Redis-based socket adapters to handle concurrent WebSocket connections and room synchronization.", bullet_style))
    story.append(Paragraph("• Implemented OAuth2 authentication using Passport.js and secure session store using MongoStore.", bullet_style))
    story.append(Spacer(1, 6))

    # Project 2
    proj_title_data2 = [
        [Paragraph("<b><a href=\"https://github.com/selva5067/merncart\" color=\"#4F46E5\">MernCart — Microservices E-Commerce Engine</a></b>", body_bold), 
         Paragraph("MongoDB, Express, React, Node.js, Redux, JWT", ParagraphStyle('RightTextBold2', parent=body_style, fontName='Helvetica-Oblique', alignment=2))]
    ]
    proj_title_table2 = Table(proj_title_data2, colWidths=[340, 200])
    proj_title_table2.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('TOPPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(proj_title_table2)
    story.append(Paragraph("• Developed a fully featured shopping engine with user dashboards, interactive product catalogs, and Stripe API integration.", bullet_style))
    story.append(Paragraph("• Designed responsive storefront layouts with React/TailwindCSS, optimizing bundle size by 28% using code-splitting.", bullet_style))
    story.append(Paragraph("• Built robust Express REST APIs following clean architecture principles, complete with role-based routing and middleware.", bullet_style))
    story.append(Spacer(1, 6))

    # Project 3
    proj_title_data3 = [
        [Paragraph("<b><a href=\"https://github.com/selva5067/taskflux\" color=\"#4F46E5\">TaskFlux — Visual Kanban Task Management Board</a></b>", body_bold), 
         Paragraph("MERN Stack, TailwindCSS, Drag & Drop API", ParagraphStyle('RightTextBold3', parent=body_style, fontName='Helvetica-Oblique', alignment=2))]
    ]
    proj_title_table3 = Table(proj_title_data3, colWidths=[340, 200])
    proj_title_table3.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('TOPPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(proj_title_table3)
    story.append(Paragraph("• Crafted a dynamic Kanban workflow application leveraging HTML5 Drag and Drop API integrated with local React state.", bullet_style))
    story.append(Paragraph("• Implemented complex MongoDB aggregations to track analytics: task distribution, visual project boards, and sprint burndown rates.", bullet_style))
    story.append(Spacer(1, 8))

    # Experience
    story.append(Paragraph("Experience", h1_style))
    exp_data = [
        [Paragraph("<b>Data Analyst Intern</b> — New Software Technologies", body_bold), 
         Paragraph("<b>June 2025 – August 2025</b>", ParagraphStyle('RightTextExp', parent=body_bold, alignment=2))],
    ]
    exp_table = Table(exp_data, colWidths=[380, 160])
    exp_table.setStyle(TableStyle([
        ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ('LEFTPADDING', (0,0), (-1,-1), 0),
        ('RIGHTPADDING', (0,0), (-1,-1), 0),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
        ('TOPPADDING', (0,0), (-1,-1), 0),
    ]))
    story.append(exp_table)
    story.append(Paragraph("• Coimbatore, India — Developed custom data parsing scripts using Python (Pandas/NumPy) to analyze user interaction workflows and feature adoption trends.", bullet_style))
    story.append(Paragraph("• Wrote highly optimized MongoDB aggregation pipelines and structured SQL queries to extract data, reducing retrieval latency by 18%.", bullet_style))
    story.append(Paragraph("• Designed interactive charting and data visualization dashboard panels to present complex telemetry insights to product managers.", bullet_style))
    story.append(Spacer(1, 8))

    # Volunteer Work
    story.append(Paragraph("Volunteer Work & Leadership", h1_style))
    story.append(Paragraph("• <b>Vice President — Nexaura Association (Present):</b> Leading student coordination for tech symposia, guest seminars, and hands-on coding challenges for 200+ attendees.", bullet_style))
    story.append(Paragraph("• <b>Coordinator — GreenPulse Club (Present):</b> Directing community drives and carbon-neutral green projects inside the campus with a team of 100+ active club members.", bullet_style))
    story.append(Paragraph("• <b>Representative — CyberRockz Association (2024 – 2025):</b> Organised cybersecurity awareness sessions and managed logistics for inter-college hackathons.", bullet_style))
    story.append(Spacer(1, 8))

    # Certifications
    story.append(Paragraph("Certifications", h1_style))
    story.append(Paragraph("• <b>MERN Stack Development Course:</b> Completed comprehensive developer certification program including React, Node.js, and MongoDB, credentials issued by GUVI Geek Network. <a href=\"https://drive.google.com/file/d/1GTuPKja8e_ggbnvKEf5YZPQWm4URuWMf/view\" color=\"#4F46E5\"><u>View Certificate</u></a>", bullet_style))

    doc.build(story)
    print("PDF Resume generated successfully at:", pdf_path)

if __name__ == "__main__":
    generate_resume()
