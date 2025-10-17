import pyttsx3
speaker =pyttsx3.init()
qna={
    "who are you":"I am your personal assistent jarvis.",
    "what is my name":"Your name is Tony stark my creator",
    "how are you":"I am a chatbot i am extremely fine sir",
    "what game do you like":"Doom 2016 a death game",
    "what do you like":"Chatting with you i like",
}
while True:
    
    query=input("Tony Stark: ")
    if (query == "quit"):
        speaker.say("Have a nice day sir")
        speaker.runAndWait()
        break
    elif (query == "exit"):
        speaker.say("Have good day sir")
        speaker.runAndWait()
        break
    else :
        print("Jarvis : "+qna[query])
        speaker.say(qna[query])
        speaker.runAndWait()