import pyautogui
import time
import subprocess
import re
import datetime
import random
import webbrowser
import threading
from urllib.parse import quote_plus


class EireeActions:

    def execute(self, intent, command):

        command = command.strip()
        now = datetime.datetime.now()
        text = command.lower()
        text = text.replace("node bar", "notepad")
        text = text.replace("note pad", "notepad")

        match = re.fullmatch(
            r"open notepad(?: for me)? and (?:write|type) (.+)",
            text
        )

        if match:
            content = command[match.start(1):match.end(1)] \
                if len(text) == len(command) else match.group(1)

            subprocess.Popen(["notepad.exe"])
            time.sleep(2)

            return (
                f"Notepad opened. Please click inside Notepad "
                f"before requesting typing."
            )
        if text.startswith("type text "):
            content = command[10:]

            time.sleep(5)
            pyautogui.write(content, interval=0.08)

            return "Typing completed."

        # Launch Windows applications
        applications = {
            "open notepad": "notepad.exe",
            "open calculator": "calc.exe",
            "open paint": "mspaint.exe",
            "open file explorer": "explorer.exe"
        }

        if text in applications:
            subprocess.Popen([applications[text]])
            return f"Opening {text.replace('open ', '')}."

        # Open websites
        websites = {
            "open google": "https://www.google.com",
            "open youtube": "https://www.youtube.com",
            "open github": "https://github.com",
            "open gmail": "https://mail.google.com"
        }

        if text in websites:
            webbrowser.open(websites[text])
            return f"Opening {text.replace('open ', '')}."

        # Web search
        if text.startswith("search for "):
            query = command[11:].strip()

            if query:
                webbrowser.open(
                    "https://www.google.com/search?q="
                    + quote_plus(query)
                )
                return f"Searching for {query}."

        # Timer
        match = re.fullmatch(
            r"set (?:a )?timer for (\d+) (seconds?|minutes?)",
            text
        )

        if match:
            amount = int(match.group(1))
            unit = match.group(2)

            seconds = amount * 60 if "minute" in unit else amount

            if not 1 <= seconds <= 86400:
                return "Please choose a duration between one second and 24 hours."

            def timer_alert():
                import winsound
                winsound.MessageBeep()

            timer = threading.Timer(seconds, timer_alert)
            timer.daemon = True
            timer.start()

            return f"Timer set for {amount} {unit}."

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