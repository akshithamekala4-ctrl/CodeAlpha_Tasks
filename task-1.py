# BASIC CHATBOT
def chat():
    print("chat something like hello and type bye for exit")
    while True:
        n=input("you: ").lower() 
        if n=="hello":
            print("stranger: Hi")
        elif n=="how are you":
            print("stranger: I'm fine, Thank you!")
        elif n=="bye":
            print("stranger: Goodbye!")
            break
        else: 
            print("sorry i can't understand")
chat()  
        