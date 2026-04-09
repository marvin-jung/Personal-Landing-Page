"""Generate Alex Kim resume in DOCX format matching the CV template."""
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn, nsdecls
from docx.oxml import parse_xml
from docx.opc.constants import RELATIONSHIP_TYPE as RT
import os

doc = Document()

# --- Page setup: narrow margins to fit on one page ---
for section in doc.sections:
    section.top_margin = Cm(1.27)     # 0.5 inch
    section.bottom_margin = Cm(1.27)
    section.left_margin = Cm(1.78)    # 0.7 inch
    section.right_margin = Cm(1.78)

style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(10)
style.paragraph_format.space_before = Pt(0)
style.paragraph_format.space_after = Pt(0)
style.paragraph_format.line_spacing = 1.0


def add_hyperlink(paragraph, text, url):
    """Add a hyperlink to a paragraph."""
    part = paragraph.part
    r_id = part.relate_to(url, 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink', is_external=True)
    hyperlink = parse_xml(
        f'<w:hyperlink {nsdecls("w")} r:id="{r_id}" {nsdecls("r")}>'
        f'  <w:r>'
        f'    <w:rPr>'
        f'      <w:rStyle w:val="Hyperlink"/>'
        f'      <w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman"/>'
        f'      <w:sz w:val="18"/>'
        f'      <w:color w:val="0563C1"/>'
        f'      <w:u w:val="single"/>'
        f'    </w:rPr>'
        f'    <w:t>{text}</w:t>'
        f'  </w:r>'
        f'</w:hyperlink>'
    )
    paragraph._p.append(hyperlink)


def add_section_header(text):
    """Add a section header with blue bottom border like the CV template."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    run = p.add_run(text)
    run.bold = True
    run.font.size = Pt(11)
    run.font.name = 'Times New Roman'
    run.font.color.rgb = RGBColor(0, 0, 0)
    # Add blue bottom border
    pPr = p._p.get_or_add_pPr()
    pBdr = parse_xml(
        f'<w:pBdr {nsdecls("w")}>'
        '  <w:bottom w:val="single" w:sz="8" w:space="1" w:color="2E5090"/>'
        '</w:pBdr>'
    )
    pPr.append(pBdr)
    return p


def add_position(title_bold, company_italic, date_text):
    """Add a position line: bold title, italic company/city, right-aligned italic date."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(2)
    # Set tab stop for right-aligned date
    tab_stops = p.paragraph_format.tab_stops
    tab_stops.add_tab_stop(Inches(7.1), alignment=WD_ALIGN_PARAGRAPH.RIGHT)

    # Bold title (e.g., "Senior Data Scientist, ")
    run_title = p.add_run(title_bold)
    run_title.bold = True
    run_title.font.size = Pt(10)
    run_title.font.name = 'Times New Roman'

    # Italic company + city/state (e.g., "Acme Analytics Inc. | San Francisco, CA")
    run_company = p.add_run(company_italic)
    run_company.italic = True
    run_company.font.size = Pt(10)
    run_company.font.name = 'Times New Roman'

    # Right-aligned italic date (e.g., "Jan 2022 - Present")
    run_date = p.add_run(f'\t{date_text}')
    run_date.italic = True
    run_date.font.size = Pt(10)
    run_date.font.name = 'Times New Roman'
    return p


def add_bullet(text):
    """Add a bullet point."""
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.left_indent = Inches(0.5)
    p.paragraph_format.first_line_indent = Inches(-0.25)
    p.clear()
    run = p.add_run(text)
    run.font.size = Pt(10)
    run.font.name = 'Times New Roman'
    return p


def add_skill_bullet(bold_label, rest_text):
    """Add a skill bullet with bold label."""
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.left_indent = Inches(0.25)
    p.paragraph_format.first_line_indent = Inches(-0.25)
    p.clear()
    run_b = p.add_run(bold_label)
    run_b.bold = True
    run_b.font.size = Pt(10)
    run_b.font.name = 'Times New Roman'
    run_r = p.add_run(rest_text)
    run_r.font.size = Pt(10)
    run_r.font.name = 'Times New Roman'
    return p


def add_project(project_name, date_text):
    """Add a project title line with right-aligned italic date."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(2)
    tab_stops = p.paragraph_format.tab_stops
    tab_stops.add_tab_stop(Inches(7.1), alignment=WD_ALIGN_PARAGRAPH.RIGHT)

    run = p.add_run(project_name)
    run.bold = True
    run.font.size = Pt(10)
    run.font.name = 'Times New Roman'

    run_date = p.add_run(f'\t{date_text}')
    run_date.italic = True
    run_date.font.size = Pt(10)
    run_date.font.name = 'Times New Roman'
    return p


def add_education(school, degree, date_text):
    """Add education line with right-aligned italic date."""
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(0)
    tab_stops = p.paragraph_format.tab_stops
    tab_stops.add_tab_stop(Inches(7.1), alignment=WD_ALIGN_PARAGRAPH.RIGHT)

    run_school = p.add_run(school)
    run_school.bold = True
    run_school.font.size = Pt(10)
    run_school.font.name = 'Times New Roman'

    run_date = p.add_run(f'\t{date_text}')
    run_date.italic = True
    run_date.font.size = Pt(10)
    run_date.font.name = 'Times New Roman'

    p2 = doc.add_paragraph()
    p2.paragraph_format.space_before = Pt(0)
    p2.paragraph_format.space_after = Pt(0)
    run_deg = p2.add_run(f'  {degree}')
    run_deg.italic = True
    run_deg.font.size = Pt(10)
    run_deg.font.name = 'Times New Roman'


# =============================================
# HEADER
# =============================================
p_name = doc.add_paragraph()
p_name.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_name.paragraph_format.space_after = Pt(2)
run_name = p_name.add_run('ALEX KIM')
run_name.bold = True
run_name.font.size = Pt(14)
run_name.font.name = 'Times New Roman'

# Contact line with LinkedIn hyperlink
p_contact = doc.add_paragraph()
p_contact.alignment = WD_ALIGN_PARAGRAPH.CENTER
p_contact.paragraph_format.space_after = Pt(4)

run1 = p_contact.add_run('Tel: 123-456-7890 | Email: ')
run1.font.size = Pt(9)
run1.font.name = 'Times New Roman'

add_hyperlink(p_contact, 'alex.kim@example.com', 'mailto:alex.kim@example.com')

run2 = p_contact.add_run(' | ')
run2.font.size = Pt(9)
run2.font.name = 'Times New Roman'

add_hyperlink(p_contact, 'LinkedIn', 'https://www.linkedin.com/in/alexkim')

run3 = p_contact.add_run(' | San Francisco, CA')
run3.font.size = Pt(9)
run3.font.name = 'Times New Roman'

# =============================================
# EXPERIENCE SUMMARY
# =============================================
add_section_header('EXPERIENCE SUMMARY')
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(2)
run = p.add_run(
    'Senior Data Scientist with 5+ years of industry experience working on '
    'high-impact projects on fraud detection, payments, and risk management.'
)
run.font.size = Pt(10)
run.font.name = 'Times New Roman'

# =============================================
# PROFESSIONAL EXPERIENCE
# =============================================
add_section_header('PROFESSIONAL EXPERIENCE')

# Position 1
add_position('Senior Data Scientist, ', 'Acme Analytics Inc. | San Francisco, CA', 'Jan 2022 - Present')
add_bullet('Improve customer acquisition by 12% YoY and productionize a new pandemic credit model by developing multivariate regression models (predict portfolio losses over macroeconomic forecasts) and quantifying the impact of monetary and fiscal policies to financial credit markets by industries.')
add_bullet('Lead model development with SQL database creation, data query automation, imputation, normalization, preprocessing (using PCA and PCR) and optimization to support usage for over 100+ global financial institutions and multiple products\u2019 releases.')
add_bullet('Drive implementation of scalable machine learning models, such as neural networks and clustering, with large time series datasets, composed of thousands of macroeconomic indicators, to deal with non-linear relationships that was impractical by the regression-based time series models.')
add_bullet('Lead and supervise an intern (who later joined the team with return offer) to research on evaluation metrics, variable selections, and cross-validation visualization dashboard. Research findings have been adopted by multiple teams across the company.')

# Position 2
add_position('Data Scientist, ', 'Zenith Data Corp. | New York, NY', 'Jun 2020 - Dec 2021')
add_bullet('Designed and developed a Python program that collects user input through JSON, constructs various types of loans with embedded options and floating rate, and calculates portfolio level risk as the output.')
add_bullet('Refactored 2000+ lines of code, implemented unit tests, and deployed programs using Python to serve daily usage for the model verification team.')

# Position 3
add_position('Data Analyst, ', 'Vertex Solutions | Austin, TX', 'Mar 2018 - May 2020')
add_bullet('In charge of an A/B test (experiment design and result analysis) leading to $8M incremental annual revenue (also convinced leadership on $3M data purchase).')
add_bullet('Collected and processed loan quality data from XX and built regression models to measure quality of debt and estimate incoming revenue, which eventually led the company\u2019s decision to purchase millions of discharged loans.')

# =============================================
# TECHNICAL SKILLS
# =============================================
add_section_header('TECHNICAL SKILLS')
add_skill_bullet('Languages/Tools: ', 'Python, R, SQL, C++, Git, LaTeX')
add_skill_bullet('Libraries/Frameworks: ', 'TensorFlow, Scikit-Learn, Pandas, NumPy, BeautifulSoup, Matplotlib')
add_skill_bullet('Machine Learning: ', 'Covariance matrix optimization, Classification (Random Forest, KNN, SVM), Regression Modeling (linear, sparse, logistic, regularized), Principal Component Analysis (PCA, PCR, sparse PCA), Clustering (K-means)')
add_skill_bullet('Stats & Experimentation: ', 'Time-Series Analysis (OLS, GMM, ARIMA, MLE), Hypothesis testing, Monte-Carlo simulations, Financial forecasting, Covariance and correlation modeling')

# =============================================
# SELECTED PROJECTS
# =============================================
add_section_header('SELECTED PROJECTS')
add_project('Movie Night', 'Sep 2021 - Dec 2021')
add_bullet('50+ raw features are first collected with web-scraping, then cleaned by removing noises and normalizing the data, later engineered to have consistent frequencies and range.')
add_bullet('Based on the selected evaluation metrics including F1 score and AUC, the voting ensemble model, composed of Decision Trees, NeuralNets, and XGBOOST with RFE feature reduction, was proven to have the best out of sample model performance.')

# =============================================
# EDUCATION
# =============================================
add_section_header('EDUCATION')
add_education('University of California, Berkeley', 'Master of Science', 'Aug 2016 - May 2018')
add_education('University of California, Los Angeles', 'Bachelor of Science', 'Sep 2012 - Jun 2016')

# =============================================
# SAVE
# =============================================
output_dir = r'C:\Users\escom365\바탕 화면\jisung-jung-homepage-linkedin'
docx_path = os.path.join(output_dir, 'resume.docx')
doc.save(docx_path)
print(f'DOCX saved: {docx_path}')
