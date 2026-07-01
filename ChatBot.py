print("--- Iam a Chatbot ---")
print("Bot: Hi! 'bye' likh kar exit karein.\n")

while True:
    user = input("Aap: ")
    user = user.lower()

    # Ekdum seedha if-elif condition
    if user == "bye":
        print("Bot: Bye bye! Phir milenge.")
        break
        
    elif user == "hello" or user == "hi":
        print("Bot: Hello! Kaise ho?")
        
    elif user == "how are you":
        print("Bot: Main badhiya hoon. Aap batao?")
    
    elif user == "what is your name":
        print("Bot: Mera naam simple python bot hai.")
        
    else:
        print("Bot: Mujhe nahi pata aap kya bol rahe ho.")