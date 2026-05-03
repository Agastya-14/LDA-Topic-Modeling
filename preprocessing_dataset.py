# preprocessing_dataset.py

import json
import re

def load_dataset(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        lines = f.readlines()
    return lines

def clean_text(text):
    # lowercase
    text = text.lower()
    # hapus tanda baca
    text = re.sub(r"[^a-zA-Z0-9\s]", " ", text)
    # hapus spasi berlebih
    text = re.sub(r"\s+", " ", text).strip()
    return text

def preprocess(file_path, output_path):
    lines = load_dataset(file_path)
    documents = []
    for i, line in enumerate(lines, start=1):
        cleaned = clean_text(line)
        documents.append({"id": i, "text": cleaned})
    
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(documents, f, ensure_ascii=False, indent=2)

if __name__ == "__main__":
    preprocess("data/surat_al-baqarah.txt", "data/al_baqarah.json")
    print("Preprocessing selesai. Output disimpan di data/al_baqarah.json")
