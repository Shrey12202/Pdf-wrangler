import json
import subprocess
import tempfile
import os


def summarize_with_gemini(text: str) -> dict:
    """
    Summarize a research paper's extracted text using Gemini CLI.
    Returns a dict with keys: title, authors, key_findings, limitations.
    """

    # Write text safely to a temp file in UTF-8
    with tempfile.NamedTemporaryFile(mode="w", delete=False, suffix=".txt", encoding="utf-8") as tmp:
        tmp.write(text)
        tmp_path = tmp.name

    prompt = """
    Summarize the following research paper.
    Return JSON with exactly these keys: 
    - title 
    - authors 
    - key_findings 
    - limitations

    Text:
    """

    try:
        # Run Gemini CLI with file input
        result = subprocess.run(
            ["gemini", "generate", "-p", prompt, "-f", tmp_path],
            capture_output=True,
            text=True,
            check=True
        )

        output = result.stdout.strip()

        # Try parsing JSON
        try:
            summary = json.loads(output)
        except json.JSONDecodeError:
            print("⚠️ Gemini output was not valid JSON, returning fallback.")
            summary = {
                "title": "N/A",
                "authors": "N/A",
                "key_findings": output[:500],  # keep partial raw output for inspection
                "limitations": "N/A",
            }

        return summary

    except subprocess.CalledProcessError as e:
        print(f"⚠️ Gemini CLI failed: {e.stderr}")
        return {
            "title": "N/A",
            "authors": "N/A",
            "key_findings": "N/A",
            "limitations": "N/A",
        }
    finally:
        # Clean up temp file
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
