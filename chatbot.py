import datetime

print("=" * 50)
print("       Welcome to Rule-Based AI Chatbot")
print("=" * 50)
print("Type 'bye', 'exit', or 'quit' to end the chat.\n")

while True:
    user = input("You: ").strip().lower()

    # Greetings
    if user in ["hello", "hi", "hey"]:
        print("Bot: Hello! Nice to meet you.")

    elif user == "good morning":
        print("Bot: Good morning! Have a wonderful day.")

    elif user == "good afternoon":
        print("Bot: Good afternoon!")

    elif user == "good evening":
        print("Bot: Good evening!")

    # Basic Questions
    elif user == "how are you":
        print("Bot: I'm doing great. Thanks for asking!")

    elif user == "what is your name":
        print("Bot: My name is NajmaBot.")

    elif user == "who created you":
        print("Bot: I was created as a Rule-Based AI Chatbot project.")

    elif user == "what can you do":
        print("Bot: I can answer simple questions using predefined rules.")

    elif user == "what is ai":
        print("Bot: AI stands for Artificial Intelligence.")

    elif user == "what is python":
        print("Bot: Python is a popular programming language used for AI, web development, automation, and more.")

    # Date
    elif user == "date":
        today = datetime.date.today()
        print("Bot:", today)

    # Time
    elif user == "time":
        now = datetime.datetime.now().strftime("%H:%M:%S")
        print("Bot:", now)

    # Joke
    elif user == "tell me a joke":
        print("Bot: Why do programmers prefer dark mode? Because light attracts bugs!")

    # Motivation
    elif user == "motivate me":
        print("Bot: Success comes from learning one step at a time. Keep going!")

    # Weather
    elif user == "weather":
        print("Bot: I can't check live weather, but I hope it's a beautiful day!")

    # Calculator
    elif user.startswith("calculate"):
        try:
            expression = user.replace("calculate", "").strip()
            answer = eval(expression)
            print("Bot:", answer)
        except:
            print("Bot: Please enter a valid calculation.")

    # Thanks
    elif user in ["thanks", "thank you"]:
        print("Bot: You're welcome!")

    # Exit
    elif user in ["bye", "exit", "quit"]:
        print("Bot: Goodbye! Have a nice day.")
        break

    # Unknown
    else:
        print("Bot: Sorry, I don't understand that. Please try another question.")
