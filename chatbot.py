import datetime

# User Name Input
name = input("Welcome, Enter your name: ")

# Greeting According to Time
presentHour = datetime.datetime.now().hour

if 5 <= presentHour < 12:
    print(f"Good Morning, {name}")
elif 12 <= presentHour < 17:
    print(f"Good Afternoon, {name}")
elif 17 <= presentHour < 20:
    print(f"Good Evening, {name}")
else:
    print(f"Good Night, {name}")


print(f"\nNamaste! Welcome {name}")
print("You can ask me basic questions. Type 'bye' to exit.\n")

# Chatbot Memory Creation [Responses]

responses = {
    "hello": "Hi! Welcome. How can I help you today?",
    "how are you": "I am doing great. Thank you for asking!",
    "who are you": "I am a smart AI chatbot designed to answer thankbasic questions.",
    "motivate me": "Success comes from consistent effort. Keep learning, stay focused, and never give up on your goals!",
    "happy": "That's wonderful to hear! Keep smiling and enjoy your day.",
    "functions?": "Functions are reusable blocks of code that perform a specific task. They help make programs organized and reduce code repetition.",
    "chatbot kya h": "A chatbot is a software application that communicates with users through text or voice and provides automated responses.",
    "python kya hai": "Python is a high-level, easy-to-learn programming language used in web development, AI, data science, and automation.",
    "ai kya hai": "Artificial Intelligence is a technology that enables machines to perform tasks that normally require human intelligence.",
    "thank you": "You're welcome! Feel free to ask if you need any help.",
    "bye": "Goodbye! Have a great day."
}

# Function to Get Chatbot Response

def getResponseOfBot(userQuestion):
    userQuestion = userQuestion.lower().strip()

    for key in responses:
        if key in userQuestion:
            return responses[key]

    return "Sorry, I don't know the answer yet. I am still learning."

# Chat Loop

while True:
    userInput = input("Please ask your questions: ")

    reply = getResponseOfBot(userInput)

    print("Bot Responce:", reply)

    if "bye" in userInput.lower():
        break