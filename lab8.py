name = input("Enter customer name: ")
feedback = input("Enter customer feedback: ")
rating = input("Enter rating (1-5): ")

print("\n" + "=" * 40)
print("       CUSTOMER FEEDBACK")
print("=" * 40)

print(f"Customer Name : {name}")
print(f"Rating        : {rating}/5")
print("\nFeedback:")
print(feedback)

print("\nProfessional Message:")
print(
    f"Dear Team,\n\n"
    f"We received valuable feedback from {name}. "
    f"The customer rated their experience {rating}/5.\n\n"
    f"Customer Feedback: {feedback}\n\n"
    f"Thank you for taking the time to share this feedback. "
    f"We appreciate your input and will use it to improve our services."
)

print("=" * 40)
