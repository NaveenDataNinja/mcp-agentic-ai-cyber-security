import PyPDF2

file_path = r"C:\M.Tech Project\MCP_Agentic_CyberAI\forensics_reports\incident_report_20260107_145532.pdf"

with open(file_path, "rb") as file:
    reader = PyPDF2.PdfReader(file)

    for page in reader.pages:
        text = page.extract_text()
        print(text)
