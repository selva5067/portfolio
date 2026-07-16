import collections
import collections.abc
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN

def create_presentation():
    prs = Presentation()
    
    # Define color scheme (similar to MERN & AI theme)
    PRIMARY_COLOR = RGBColor(17, 22, 37)      # Deep Slate Blue (#111625)
    SECONDARY_COLOR = RGBColor(79, 70, 229)   # Indigo/Royal Blue (#4F46E5)
    TEXT_COLOR = RGBColor(60, 60, 60)         # Soft Black/Gray
    HIGHLIGHT_COLOR = RGBColor(236, 72, 153)  # Hot Pink (#EC4899)
    WHITE = RGBColor(255, 255, 255)
    LIGHT_GRAY = RGBColor(245, 247, 250)

    # Helper function to set slide background
    def set_background(slide, color):
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = color

    # Helper to add standard title + subtitle
    def add_title_slide(prs, title_text, subtitle_text):
        slide_layout = prs.slide_layouts[6] # Blank
        slide = prs.slides.add_slide(slide_layout)
        set_background(slide, PRIMARY_COLOR)
        
        # Add Title Box
        txBox = slide.shapes.add_textbox(Inches(0.5), Inches(2.2), Inches(9), Inches(2))
        tf = txBox.text_frame
        p = tf.add_paragraph()
        p.text = title_text
        p.font.size = Pt(40)
        p.font.bold = True
        p.font.color.rgb = WHITE
        p.alignment = PP_ALIGN.LEFT
        
        # Add Subtitle Box
        p2 = tf.add_paragraph()
        p2.text = subtitle_text
        p2.font.size = Pt(20)
        p2.font.color.rgb = HIGHLIGHT_COLOR
        p2.alignment = PP_ALIGN.LEFT
        
        return slide

    # Helper to add standard content slide
    def add_content_slide(prs, phase_num, phase_name, points):
        slide_layout = prs.slide_layouts[6] # Blank
        slide = prs.slides.add_slide(slide_layout)
        set_background(slide, LIGHT_GRAY)
        
        # Add Header Frame
        headerBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.4), Inches(9), Inches(1))
        tf_header = headerBox.text_frame
        p_header = tf_header.add_paragraph()
        p_header.text = f"Phase {phase_num}: {phase_name}"
        p_header.font.size = Pt(32)
        p_header.font.bold = True
        p_header.font.color.rgb = SECONDARY_COLOR
        
        # Add Content Box
        contentBox = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9), Inches(5))
        tf_content = contentBox.text_frame
        tf_content.word_wrap = True
        
        for point in points:
            p = tf_content.add_paragraph()
            p.text = point
            p.font.size = Pt(16)
            p.font.color.rgb = TEXT_COLOR
            p.space_after = Pt(14)
            p.level = 0
            
        return slide

    # Slide 1: Title
    add_title_slide(prs, "SDLC in Action", "A Case Study on Portfolio & Resume Builder Creation")

    # Slide 2: Intro
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_background(slide, LIGHT_GRAY)
    headerBox = slide.shapes.add_textbox(Inches(0.5), Inches(0.4), Inches(9), Inches(1))
    tf_header = headerBox.text_frame
    p_header = tf_header.add_paragraph()
    p_header.text = "The 7-Phase Software Development Life Cycle"
    p_header.font.size = Pt(32)
    p_header.font.bold = True
    p_header.font.color.rgb = PRIMARY_COLOR
    
    contentBox = slide.shapes.add_textbox(Inches(0.5), Inches(1.5), Inches(9), Inches(5))
    tf_content = contentBox.text_frame
    tf_content.word_wrap = True
    p = tf_content.add_paragraph()
    p.text = "In software engineering, the Software Development Life Cycle (SDLC) provides a structured methodology to build high-quality products. We will explore how these 7 key phases guided the creation of our portfolio website and CV generation system:"
    p.font.size = Pt(16)
    p.font.color.rgb = TEXT_COLOR
    p.space_after = Pt(16)
    
    phases = [
        "1. Planning - Defining stack, scope, and target goals.",
        "2. Analysis - Detailing specifications and core user credentials.",
        "3. Design - Architecting visual guidelines, templates, and UI components.",
        "4. Develop - Writing HTML, CSS stylesheets, Javascript, and Python compilers.",
        "5. Test - QA checking icon assets, margin clipping, and cross-device display.",
        "6. Deploy - Hosting files on local dev servers and loading candidate resources.",
        "7. Maintain - Swapping roles, updating contact inputs, and re-compiling artifacts."
    ]
    for ph in phases:
        p_ph = tf_content.add_paragraph()
        p_ph.text = ph
        p_ph.font.size = Pt(13)
        p_ph.font.bold = True
        p_ph.font.color.rgb = SECONDARY_COLOR
        p_ph.space_after = Pt(6)

    # Slides 3-9: The 7 Phases
    add_content_slide(prs, "1", "Planning", [
        "• Scope Definition: Plan an interactive single-page portfolio alongside a compiled downloadable PDF CV.",
        "• Goal Alignment: Design a layout showcasing a B.Tech Artificial Intelligence and Data Science student's background.",
        "• Tech Stack Selection: Chose HTML5, Vanilla CSS, Vanilla Javascript, and Python ReportLab for the resume builder."
    ])
    
    add_content_slide(prs, "2", "Analysis", [
        "• Content Specifications: Collected user information including university location (RVS Coimbatore), email, and LinkedIn handles.",
        "• Certification Logging: Planned inclusion of the GUVI MERN stack development certification.",
        "• Structural Guidelines: Defined the four required sections: (1) Hero, (2) My Work, (3) Why Me, (4) Contact Details with download button."
    ])
    
    add_content_slide(prs, "3", "Design", [
        "• Visual System Design: Structured a glassmorphism card theme using HSL coordinates.",
        "• Animation Outlines: Styled active background flows (moving glows) and floating coding particles.",
        "• Layout Architecture: Formatted a circular cropped profile frame with custom border spacers to frame your headshot, and styled code terminal displays."
    ])
    
    add_content_slide(prs, "4", "Develop (Coding)", [
        "• Markup & Layout: Programmed HTML tags in index.html and grid/glassmorphic alignments in style.css.",
        "• Interactive Mechanics: Programmed state variables in script.js to control console trigger selections and modal logs.",
        "• Dynamic CV Builder: Wrote generate_pdf.py Python rules to lay out resume tables, sections, and margins."
    ])
    
    add_content_slide(prs, "5", "Test (QA)", [
        "• Defect Identification: Identified missing brand icons (GitHub/LinkedIn) due to major version shifts in Lucide CDNs.",
        "• Layout & Boundary Testing: Caught text cutoffs on the PDF sheet print borders.",
        "• Bug Fixing: Locked Lucide to v0.468.0 and restructured PDF contact lines into a centered two-row clickable layout."
    ])
    
    add_content_slide(prs, "6", "Deploy", [
        "• Live Hosting: Launched a background HTTP server on port 8000 to preview modifications live.",
        "• Resource Binding: Linked the newly uploaded suit-and-tie photo (candidate-photo.jpg) to replace the hero image.",
        "• PDF Generation: Executed generate_pdf.py to create the production-ready resume.pdf."
    ])
    
    add_content_slide(prs, "7", "Maintain", [
        "• Content Adjustments: Swapped professional role entries in both CV and website to 'Data Analyst Intern'.",
        "• Detail Upgrades: Updated personal contact data directly in source code templates (phone number: 6381366289).",
        "• Build Automation: Kept resume compiler updated for single-click PDF re-generation."
    ])

    # Slide 10: Conclusion
    slide_layout = prs.slide_layouts[6]
    slide = prs.slides.add_slide(slide_layout)
    set_background(slide, PRIMARY_COLOR)
    
    txBox = slide.shapes.add_textbox(Inches(0.5), Inches(2.2), Inches(9), Inches(1.5))
    tf = txBox.text_frame
    p = tf.add_paragraph()
    p.text = "SDLC Cycle Complete"
    p.font.size = Pt(40)
    p.font.bold = True
    p.font.color.rgb = WHITE
    
    p2 = tf.add_paragraph()
    p2.text = "You now have a production-ready portfolio built following industrial software standards."
    p2.font.size = Pt(18)
    p2.font.color.rgb = HIGHLIGHT_COLOR
    p2.space_before = Pt(10)

    prs.save("SDLC_Portfolio_Presentation.pptx")
    print("PPTX file generated successfully.")

if __name__ == "__main__":
    create_presentation()
