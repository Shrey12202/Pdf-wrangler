import os
from src.extract import extract_text_from_pdfs
from src.summarize import summarize_with_gemini
from src.save import save_results

def main():
    pdf_folder = input("Enter the folder path containing your PDFs: ").strip()
    if not os.path.isdir(pdf_folder):
        print("❌ Invalid folder path.")
        return

    print(f"📂 Scanning folder: {pdf_folder}")
    extracted = extract_text_from_pdfs(pdf_folder)

    results = []
    for fname, text in extracted.items():
        print(f"📝 Summarizing: {fname}")
        summary = summarize_with_gemini(text)
        summary["filename"] = fname
        results.append(summary)

    os.makedirs("output", exist_ok=True)
    save_results(results, "output/summaries.csv", "output/summaries.md")
    print("✅ Summaries saved in /output")

if __name__ == "__main__":
    main()
