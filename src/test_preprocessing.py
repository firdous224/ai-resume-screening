from preprocessing import clean_text
import os

# Paths
input_folder = os.path.join("data", "extracted_text")
output_folder = os.path.join("data", "cleaned_text")
os.makedirs(output_folder, exist_ok=True)

files = [f for f in os.listdir(input_folder) if f.endswith(".txt")]
print(f"Found {len(files)} extracted resumes to clean.\n")

for file in files:
    input_path = os.path.join(input_folder, file)
    output_path = os.path.join(output_folder, file)

    with open(input_path, "r", encoding="utf-8") as f:
        raw_text = f.read()

    cleaned = clean_text(raw_text)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(cleaned)

    print(f"✅ Cleaned and saved: {output_path}")

print("\nAll resumes cleaned successfully! 🎉")
