import os
import time
import PyPDF2
import pandas as pd
import re

# Folder where PDFs are generated
folder_path = r"C:\M.Tech Project\MCP_Agentic_CyberAI\forensics_reports"

# Excel output file
excel_file = r"C:\M.Tech Project\Pdf extractor\forensics_output.xlsx"

def extract_data_from_pdf(file_path, file_name):
    with open(file_path, "rb") as file:
        reader = PyPDF2.PdfReader(file)
        text = ""

        for page in reader.pages:
            text += page.extract_text()

    # Extract fields
    generated_time = re.search(r"Generated at:\s*(.*)", text)
    ip = re.search(r"IP:\s*(.*)", text)
    username = re.search(r"Username:\s*(.*)", text)
    summary = re.search(r"Summary:\s*(.*)", text)
    note = re.search(r"note:\s*(.*)", text)

    return {
        "File Name": file_name,
        "Generated Time": generated_time.group(1) if generated_time else "",
        "IP Address": ip.group(1) if ip else "",
        "Username": username.group(1) if username else "",
        "Summary": summary.group(1) if summary else "",
        "Note": note.group(1) if note else ""
    }

# Continuous monitoring
print("Monitoring folder for new PDF files...")

while True:

    # If Excel exists → read existing file names
    if os.path.exists(excel_file):
        existing_df = pd.read_excel(excel_file)
        processed_files = set(existing_df["File Name"].tolist())
    else:
        existing_df = pd.DataFrame()
        processed_files = set()

    new_records = []

    # Check all PDFs
    for file_name in os.listdir(folder_path):
        if file_name.endswith(".pdf") and file_name not in processed_files:
            file_path = os.path.join(folder_path, file_name)
            print(f"Processing new file: {file_name}")
            record = extract_data_from_pdf(file_path, file_name)
            new_records.append(record)

    if new_records:
        new_df = pd.DataFrame(new_records)
        final_df = pd.concat([existing_df, new_df], ignore_index=True)
        final_df.to_excel(excel_file, index=False)
        print("Excel updated successfully!\n")

    time.sleep(10)  # Check every 10 seconds
