#This is a prototype chatbot
# This qna is a dictionary of question answer
qna = {
    "hello":"Hi",
    "hi":"Hello",
    "how are you":"I am fine. I am a chatbot obviously",
    "what is your name":"My name is SIRIUS",
    "your name":"My name is SIRIUS",
    "i love you":"I Love You Too",
}
# An infinite LOOP so user can enter its message continously
while True:
    qs = input("User > ")
    if (qs== "quit"):
        break
    else:
        print("Chatbot : "+qna[qs])