import os
import PyPDF2
import pandas as pd
import re

# Folder where PDFs are stored
folder_path = r"C:\M.Tech Project\MCP_Agentic_CyberAI\forensics_reports"

# List to store extracted data
data_list = []

# Loop through all PDF files
for file_name in os.listdir(folder_path):
    if file_name.endswith(".pdf"):
        file_path = os.path.join(folder_path, file_name)

        with open(file_path, "rb") as file:
            reader = PyPDF2.PdfReader(file)
            text = ""

            for page in reader.pages:
                text += page.extract_text()

        # Extract required fields using regex
        generated_time = re.search(r"Generated at:\s*(.*)", text)
        ip = re.search(r"IP:\s*(.*)", text)
        username = re.search(r"Username:\s*(.*)", text)
        summary = re.search(r"Summary:\s*(.*)", text)
        note = re.search(r"note:\s*(.*)", text)

        data_list.append({
            "File Name": file_name,
            "Generated Time": generated_time.group(1) if generated_time else "",
            "IP Address": ip.group(1) if ip else "",
            "Username": username.group(1) if username else "",
            "Summary": summary.group(1) if summary else "",
            "Note": note.group(1) if note else ""
        })

# Convert to DataFrame
df = pd.DataFrame(data_list)

# Save to CSV
df.to_csv("forensics_output.csv", index=False)

print("All PDFs processed and saved to CSV successfully!")
