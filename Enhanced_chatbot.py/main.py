print("Welcome to the Enhanced Chatbot!")

name = input("What is your name? ")

print(f"Hello, {name}! Nice to meet you.")

while True:
    mood = input("\nHow are you feeling today? ").lower()

    if mood == "happy":
        print("That's great! I hope your day keeps getting better!")
    elif mood == "sad":
        print("I'm sorry you're feeling sad. Tomorrow is a new day!")
    elif mood == "angry":
        print("It might help to take a deep breath or go for a walk.")
    elif mood == "excited":
        print("Awesome! What's making you so excited?")
    elif mood == "tired":
        print("Don't forget to get some rest when you can.")
    else:
        print("Thank you for sharing how you're feeling.")

    activity = input("What have you been doing today? ")
    print(f"That sounds interesting! You said: {activity}")

    again = input("Would you like to continue chatting? (yes/no): ").lower()

    if again != "yes":
        print(f"Goodbye, {name}! Have a wonderful day!")
        break