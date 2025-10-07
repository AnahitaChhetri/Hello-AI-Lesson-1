name=input("Hello! I am AI Chatbot. What's your name?")
print(f"Nice to meet you, {name}!")
feeling=input("How are you feeling today? good/bad:").lower()
if feeling=="good":
    print("That's nice!")
elif feeling=="bad":
    print("I'm sorry to hear that!")
else:
    print("I get it-feelings are hard to put into words sometimes.")

print("Goodbye! It was nice chatting with you!")