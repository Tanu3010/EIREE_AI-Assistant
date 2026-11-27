import datetime
import random
import webbrowser
import threading
from urllib.parse import quote_plus


class EireeActions:

    def execute(self, intent, command):

        command = command.strip()
        now = datetime.datetime.now()

        if intent == "unknown":
            return "Sorry, I couldn't understand your command."

        elif command.lower() in {"stop", "cancel"}:
            return "Please specify what you want to stop."

        elif intent == "play_music":
            webbrowser.open("https://music.youtube.com/")
            return "Opening YouTube Music."

        elif intent == "general_joke":
            return random.choice([
                "Why do programmers prefer dark mode? Because light attracts bugs!",
                "Why was the computer cold? It left its Windows open!",
                "Why do Java developers wear glasses? Because they don't C sharp!"
            ])

        elif intent == "datetime_query":
            return now.strftime(
                "Today is %A, %d %B %Y. The time is %I:%M %p."
            )

        elif intent == "weather_query":
            webbrowser.open(
                "https://www.google.com/search?q="
                + quote_plus(command)
            )
            return "Opening weather information."

        elif intent == "general_greet":
            return "Hello! I am EIREE. How can I assist you?"

        elif intent == "general_quirky":
            return "I am EIREE, your intelligent AI assistant."

        elif intent == "qa_factoid":
            webbrowser.open(
                "https://www.google.com/search?q="
                + quote_plus(command)
            )
            return "Opening search results for your question."

        elif intent == "alarm_set":
            return "I recognized your alarm request. Alarm scheduling is not yet enabled."

        elif intent == "iot_switch_off":
            return "Smart device control requires a connected device."

        elif intent == "iot_switch_on":
            return "Smart device control requires a connected device."

        else:
            return (
                f"I recognized the intent {intent.replace('_', ' ')}, "
                "but this action is not yet supported."
            )


if __name__ == "__main__":

    from eiree_backend import EireeBackend

    backend = EireeBackend()
    actions = EireeActions()

    print("EIREE AI Assistant - Action Engine Ready\n")

    while True:

        command = input("You: ")

        if command.strip().lower() == "exit":
            break

        result = backend.predict_intent(command)

        response = actions.execute(
            result["intent"], command
        )

        print("Intent:", result["intent"])
        print("EIREE:", response)
        print()