from pathlib import Path
file_path = Path(__file__).parent / "faq.md"
content = file_path.read_text(encoding="utf-8")
print("=" * 50)
print("       COLLEGE FAQ HELPER")
print("=" * 50)
sections = content.split("## ")
for section in sections:
    section = section.strip()
    if not section or section.startswith("#"):
        continue
    lines = section.split("\n")
    question = lines[0].strip()
    answer = " ".join(line.strip() for line in lines[1:] if line.strip())
    if answer:
        print("\nQuestion:", question)
        print("Answer:", answer)
        print("-" * 50)
print("\nAll FAQ sections loaded successfully!")