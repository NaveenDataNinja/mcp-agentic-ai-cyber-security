import os
import time
import PyPDF2
import pandas as pd
import re

# Folder where PDFs are generated
folder_path = r"C:\M.Tech Project\MCP_Agentic_CyberAI\forensics_reports"

# Output CSV file
output_file = "forensics_output.csv"

def extract_data_from_pdf(file_path, file_name):
    try:
        with open(file_path, "rb") as file:
            reader = PyPDF2.PdfReader(file)
            text = ""

            for page in reader.pages:
                extracted = page.extract_text()
                if extracted:
                    text += extracted

        # Extract required fields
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

    except Exception:
        print(f"Skipping file (still writing or corrupted): {file_name}")
        return None


print("Monitoring folder for new PDF files...\n")

while True:

    # Read already processed files
    if os.path.exists(output_file):
        existing_df = pd.read_csv(output_file)
        processed_files = set(existing_df["File Name"].tolist())
    else:
        processed_files = set()

    new_records = []

    # Check for new PDFs
    for file_name in os.listdir(folder_path):
        if file_name.endswith(".pdf") and file_name not in processed_files:
            file_path = os.path.join(folder_path, file_name)
            print(f"Processing: {file_name}")
            record = extract_data_from_pdf(file_path, file_name)

            if record:   # Only append valid records
                new_records.append(record)

    # Append new data safely
    if new_records:
        df = pd.DataFrame(new_records)

        try:
            if os.path.exists(output_file):
                df.to_csv(output_file, mode='a', header=False, index=False)
            else:
                df.to_csv(output_file, index=False)

            print("CSV updated successfully!\n")

        except PermissionError:
            print("CSV file is open. Please close it to continue...\n")

    time.sleep(10)  # Check every 10 seconds
