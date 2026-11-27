from datetime import datetime
from zoneinfo import ZoneInfo
from urllib.parse import quote_plus
import random


class EireeWebActions:

    def execute(self, intent, command):

        command = command.strip()
        text = command.lower()

        if intent == "unknown":
            return "Sorry, I couldn't understand your command."

        elif intent == "general_greet":
            return (
                "Hello! I am EIREE. "
                "How can I assist you today?"
            )

        elif intent == "datetime_query":
            now = datetime.now(ZoneInfo("Asia/Kolkata"))

            return now.strftime(
                "Today is %A, %d %B %Y. "
                "The time is %I:%M %p IST."
            )

        elif intent == "general_joke":
            return random.choice([
                "Why do programmers prefer dark mode? "
                "Because light attracts bugs!",

                "Why did the developer go broke? "
                "Because they used up all their cache!",

                "There are 10 types of people: "
                "those who understand binary and those who don't."
            ])

        elif intent == "play_music":
            return (
                "Let's enjoy some music! 🎵\n\n"
                "[Open YouTube Music](https://music.youtube.com/)"
            )

        elif intent == "weather_query":
            url = (
                "https://www.google.com/search?q="
                + quote_plus(command)
            )

            return f"[View weather information]({url})"

        elif intent in {"web_search", "qa_factoid"}:

            query = (
                command[11:].strip()
                if text.startswith("search for ")
                else command
            )

            url = (
                "https://www.google.com/search?q="
                + quote_plus(query)
            )

            return (
                "Here are the search results for your request.\n\n"
                f"[View search results]({url})"
            )

        elif intent == "application_launch":

            websites = {
                "open google": "https://www.google.com",
                "open youtube": "https://www.youtube.com",
                "open github": "https://github.com",
                "open gmail": "https://mail.google.com"
            }

            if text in websites:
                name = command[5:].strip()
                return f"[Open {name}]({websites[text]})"

            return (
                "Local application control is available "
                "in the EIREE desktop version."
            )

        elif intent == "general_quirky":
            return (
                "I am EIREE, your intelligent digital companion, "
                "powered by Machine Learning and NLP."
            )

        elif intent in {"alarm_set", "timer_set"}:
            return (
                "I recognized your request. "
                "Scheduling is not yet enabled in the web version."
            )

        elif intent.startswith("iot_"):
            return "Smart device control requires a connected device."

        else:
            return (
                f"I recognized your intent as "
                f"**{intent.replace('_', ' ').title()}**, "
                "but this action is not yet supported."
            )