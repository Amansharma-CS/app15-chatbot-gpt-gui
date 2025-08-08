import openai


class Chatbot:
    def __init__(self):
       openai.api_key = "

    def get_response(self, user_input):
        response = openai.Completion.create(
            engine="text-davinci-003",
            prompt=user_input,
            temperature=0.5,
            max_tokens=4000
        ).choices[0].text()
        return response

if __name__ == "__main__":
    chatbot = Chatbot()
    response = chatbot.get_response("Hello, how are you?")
    print(response)