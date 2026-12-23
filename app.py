from flask import Flask, render_template
from pathlib import Path

app = Flask(__name__)

FAQ_FILE = Path(__file__).parent / "data" / "faq.md"


def read_faq():
    sections = []
    content = FAQ_FILE.read_text(encoding="utf-8")

    for line in content.splitlines():
        if line.startswith("## "):
            sections.append({
                "question": line[3:].strip(),
                "answer": ""
            })
        elif sections and line.strip():
            sections[-1]["answer"] += " " + line.strip()

    return sections


@app.route("/")
def home():
    faqs = read_faq()
    return render_template("index.html", faqs=faqs)
if __name__ == "__main__":
    app.run(debug=True)