# We are programming a personal chat assistant (Rule based AI chatbot).


print("Welcome to your personal chat assistant")
User = input("Please enter your name: ")

import datetime
import time

present_time = datetime.datetime.now().hour

if 5 <= present_time >= 11:
    print ("Good Morning", User)
elif 11 <= present_time >= 5:
    print ("Good Afternoon", User)
elif 5 <= present_time >= 9:
    print ("Good Evening", User)
else:
    print("It's Late Night", User)

# This is chatbot memory creation the question that a user will ask and the answers chatbot will give
# for that we will create a dictonary

Bot_Memory = {
    "hi": "Hello",
    "how are you?": "I am good, what about you",
    "motivate me": "Keep learning and do not loose hope it's all on you work hard and bacome deserving for what you want to achieve",
    "can you be my friend?": "Yes, why not you can share anything to me",
    "tell me about Python": "Python is one of the best laguage to learn, it is beginner friendly and sustainable future skill",
    "who are you?": "I am your chat assistant you can ask me any question, I will help you out with it",
    "who build you?": "The develop of this chat assistance is Saurabh, it is a mini project of him"
}
# if the questions are not there are the dictonary for that the code is 

# Bot respose logic
def get_bot_response(User_question):
    User_question = User_question.lower()
    for eachkey in Bot_Memory:
        if eachkey in User_question:
            return Bot_Memory[eachkey]
    return "I am not sure about this but I am learning soon I will get information about it"


# User asking question

while True:
    user_input = input("Ask your question: ")
    reply = get_bot_response(user_input)
    print("Bot response: ", reply)
    if "bye" in user_input.lower():
        break