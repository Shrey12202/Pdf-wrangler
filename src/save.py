# src/save.py
import csv

def save_results(results: list, csv_path: str, md_path: str):
    if not results:
        print("⚠️ No results to save.")
        return

    # Save CSV
    keys = ["filename", "title", "authors", "key_findings", "limitations"]
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=keys)
        writer.writeheader()
        for row in results:
            writer.writerow(row)

    # Save Markdown
    with open(md_path, "w", encoding="utf-8") as f:
        for r in results:
            f.write(f"## {r.get('title','N/A')}\n")
            f.write(f"- **Filename**: {r.get('filename','N/A')}\n")
            f.write(f"- **Authors**: {r.get('authors','N/A')}\n")
            f.write(f"- **Key Findings**: {r.get('key_findings','N/A')}\n")
            f.write(f"- **Limitations**: {r.get('limitations','N/A')}\n\n")
