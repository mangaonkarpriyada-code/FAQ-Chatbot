# FAQ Assistant Chatbot
# Developed using Python

print("=" * 50)
print("       Welcome to FAQ Assistant Chatbot")
print("=" * 50)

print("\nHello! I am your FAQ Assistant.")
print("I can help you with:")
print("1. Courses")
print("2. Admission")
print("3. Library")
print("4. Events")
print("5. Contact Information")
print("\nType 'exit' to end the conversation.\n")


# FAQ Knowledge Base

faq = {

    "hello": 
    "Hello! Welcome to FAQ Assistant. How can I help you today?",

    "hi":
    "Hi! Welcome to FAQ Assistant. Ask me your questions.",

    "course":
    "We offer courses in Computer Engineering, Information Technology, Electronics and other technical fields.",

    "courses":
    "We offer courses in Computer Engineering, Information Technology, Electronics and other technical fields.",

    "admission":
    "Admission is based on eligibility criteria and entrance examination requirements. Please check the official admission portal for details.",

    "library":
    "The library is open from 8 AM to 6 PM on working days. Students can access books, journals and digital resources.",

    "events":
    "The college conducts technical workshops, seminars, hackathons, cultural programs and sports activities.",

    "contact":
    "You can contact the college administration through the official email address or phone number available on the college website.",

    "fees":
    "The fee structure depends on the selected course. Please contact the administration department for detailed information."

}


# Chatbot Loop

while True:

    user_input = input("You: ").lower()


    if user_input == "exit":
        print("Bot: Thank you for using FAQ Assistant Chatbot. Goodbye!")
        break


    response_found = False


    for keyword in faq:

        if keyword in user_input:
            print("Bot:", faq[keyword])
            response_found = True
            break


    if response_found == False:
        print("Bot: Sorry, I could not understand your question.")
        print("Please ask about courses, admission, library, events, fees, or contact information.")