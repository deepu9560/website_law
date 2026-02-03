from docx import Document

doc = Document()
doc.add_heading('Indian Legal Assistant AI: Project Report', 0)

doc.add_heading('Context', level=1)
doc.add_paragraph(
    'The Indian Legal Assistant AI is designed to provide instant, accessible legal guidance to Indian citizens. In a country with complex laws and limited access to affordable legal advice, many people struggle to understand their rights and the legal remedies available to them.'
)

doc.add_heading('Problem Statement', level=1)
doc.add_paragraph(
    'There is a significant gap in legal awareness and access to professional legal help, especially for those in remote or underserved areas. Traditional legal consultation is often expensive, time-consuming, and intimidating for the common person.'
)

doc.add_heading('Objective', level=1)
doc.add_paragraph(
    'The objective of this project is to create an AI-powered platform that analyzes user queries, identifies relevant laws (IPC, Contract Act, IT Act, etc.), and provides clear, actionable legal information in both English and Hindi.'
)

doc.add_heading('Technologies Used', level=1)
doc.add_paragraph(
    'The project uses Python, Streamlit for the web interface, machine learning models for case prediction, Googletrans for translation, and CSV/JSON for legal data storage.'
)

doc.add_heading('Conclusion', level=1)
doc.add_paragraph(
    'This tool empowers users with instant legal insights, bridging the gap between citizens and the justice system, and promoting legal literacy across India.'
)

doc.save('project_report_indian_legal_assistant_ai.docx') 