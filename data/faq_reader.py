from pathlib import Path
FAQ_FILE = Path(__file__).parent / "faq.md"
def read_faq(path):
    sections = []
    if not path.exists():
        print("FAQ file not found!")
        return sections
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            sections.append({
                "title": line[3:].strip(),
                "text": ""
            })
        elif sections and line.strip():
            sections[-1]["text"] += " " + line.strip()
    return sections
def show_topics(sections):
    print("\n--- COLLEGE FAQ TOPICS ---")
    for i, section in enumerate(sections, start=1):
        print(f"{i}. {section['title']}")
def show_all(sections):
    print("\n--- ALL FAQ ANSWERS ---")
    for section in sections:
        print(f"\n{section['title']}")
        print("-" * 30)
        print(section["text"])
def search_faq(sections):
    keyword = input("\nEnter your question: ").strip().lower()
    if not keyword:
        print("Please enter a keyword.")
        return
    found = False
    for section in sections:
        if keyword in section["title"].lower() or keyword in section["text"].lower():
            print(f"\nTopic: {section['title']}")
            print("Answer:", section["text"])
            found = True
    if not found:
        print("Sorry! No matching information found.")
def main():
    sections = read_faq(FAQ_FILE)
    if not sections:
        print("No FAQ information available.")
        return
    print("=" * 40)
    print("       COLLEGE FAQ ASSISTANT")
    print("=" * 40)
    while True:
        print("\n1. View FAQ Topics")
        print("2. View All Answers")
        print("3. Search FAQ")
        print("4. Exit")
        choice = input("\nEnter your choice: ").strip()
        if choice == "1":
            show_topics(sections)
        elif choice == "2":
            show_all(sections)
        elif choice == "3":
            search_faq(sections)
        elif choice == "4":
            print("\nThank you for using College FAQ Assistant!")
            break
        else:
            print("Invalid choice! Please select 1 to 4.")
if __name__ == "__main__":
    main()