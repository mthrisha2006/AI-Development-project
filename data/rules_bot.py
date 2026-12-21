print("=" * 45)
print("       COLLEGE FAQ CHATBOT")
print("=" * 45)
print("Hello! Welcome to College FAQ Helper.")
print("Ask me about Library, Exam, Attendance, Bus, Hostel.")
print("Type 'bye' to exit.\n")
while True:
    question = input("You: ").lower().strip()
    if question == "bye":
        print("Bot: Thank you! Have a nice day!")
        break
    elif "library" in question and "fine" in question:
        print("Bot: Late book fine is Rs. 2 per day.")
    elif "library" in question or "timing" in question:
        print("Bot: Library is open Monday to Saturday, 8:30 AM to 6 PM.")
    elif "exam" in question or "hall ticket" in question:
        print("Bot: Download your hall ticket from the student portal one week before exams.")
    elif "attendance" in question:
        print("Bot: You need at least 75% attendance to write the semester exam.")
    elif "bus" in question:
        print("Bot: Apply for a bus pass at the transport office with your fee receipt and one photo.")
    elif "hostel" in question:
        print("Bot: Hostel gates close at 8:30 PM.")
    elif "bonafide" in question:
        print("Bot: Request your bonafide certificate at the college office. It takes two working days.")
    else:
        print("Bot: Sorry, I don't know that answer. Please contact the college office.")
    print()