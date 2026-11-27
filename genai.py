import google.generativeai as genai
API_KEY="AIzaSyCSv1CeKHhAXaG7VoSDny7PNQfpjP4yU2E"
genai.configure(api_key=API_KEY)
model=genai.GenerativeModel("gemini-2.0-flash")
chat=model.start_chat()
pred=" = hey i need proper working study materias for the following. i just need top website to refer to, top youtube links(2/3based on views and likes and reviews),top textbooks to refer , all these with workable links of each, please remember the links u must provide must work , no anamolies, and just this, no extra content. everytime start with (hey student, welcome to vidyamitra resource planner), and end it with, (i hope you fine this resource helpful. feel free to ask questions), print it in normal and very formal way. like 123 points and abc main points. no extra content or star marks.every time please check whether the youtube links are working or not, also print in structured way , dont print links double time.. "
print("Chat with Gemini! Type 'exit' to quit.")
while True:
    user_input = input("You: ")
    if user_input.lower() == 'exit':
        print("Exiting chat. Goodbye!")
        break
    response = chat.send_message(user_input+pred)
    print("Gemini: " + response.text)