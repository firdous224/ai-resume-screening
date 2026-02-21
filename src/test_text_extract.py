import os
from utils_text_extract import extract_text

# Folder containing all resumes
resumes_folder = os.path.join("data", "resumes")

# Where to save extracted text files
output_folder = os.path.join("data", "extracted_text")
os.makedirs(output_folder, exist_ok=True)

# List all PDF and DOCX files
files = [f for f in os.listdir(resumes_folder) if f.lower().endswith((".pdf", ".docx"))]

print(f"Found {len(files)} resumes to process.\n")

for filename in files:
    file_path = os.path.join(resumes_folder, filename)
    print(f"Reading: {filename}")

    # Extract the text
    text = extract_text(file_path)

    # Save extracted text to .txt file
    txt_name = os.path.splitext(filename)[0] + ".txt"
    output_path = os.path.join(output_folder, txt_name)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"✅ Saved extracted text to {output_path}\n")

print("All resumes processed successfully! 🎉")
