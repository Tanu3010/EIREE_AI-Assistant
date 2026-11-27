from pathlib import Path
import threading
import queue
import customtkinter as ctk

from eiree_backend import EireeBackend
from eiree_actions import EireeActions
from eiree_voice import EireeVoice


# ==========================================
# THEME CONFIGURATION
# ==========================================

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")

BACKGROUND = ("#F5F3FF", "#100D1C")
PANEL = ("#FFFFFF", "#1D1830")
ACCENT = ("#6D28D9", "#C4B5FD")
PRIMARY = "#7C3AED"
HOVER = "#9333EA"
SECONDARY = ("#EDE9FE", "#302447")
SECONDARY_HOVER = ("#DDD6FE", "#49365D")
MUTED = ("#64748B", "#A5A0B8")
TEXT = ("#24183D", "#F5F3FF")
BORDER = ("#DDD6FE", "#49365D")


# ==========================================
# MAIN APPLICATION
# ==========================================

class EireeApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("EIREE - Intelligent AI Assistant")
        icon_path = Path(__file__).resolve().parent / "assets" / "eiree.ico"

        if icon_path.exists():
            self.iconbitmap(str(icon_path))
        self.geometry("1000x800")
        self.minsize(800, 650)
        self.configure(fg_color=BACKGROUND)

        self.backend = EireeBackend()
        self.actions = EireeActions()
        self.voice = EireeVoice()

        self.events = queue.Queue()

        self.busy = False
        self.session_active = True
        self.awaiting_confirmation = False

        self.create_interface()

        self.set_busy(True)

        self.after(100, self.process_events)
        self.after(500, self.introduce)


    # ==========================================
    # USER INTERFACE
    # ==========================================

    def create_interface(self):

        # Header

        header = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )
        header.pack(fill="x", padx=30, pady=(10, 0))

        self.theme_selector = ctk.CTkSegmentedButton(
            header,
            values=["Light", "Dark"],
            command=self.change_theme,
            selected_color=PRIMARY,
            selected_hover_color=HOVER,
            unselected_color=SECONDARY,
            unselected_hover_color=SECONDARY_HOVER,
            text_color=("#24183D", "#FFFFFF"),
            width=140
        )

        self.theme_selector.pack(anchor="e")
        self.theme_selector.set("Dark")

        ctk.CTkLabel(
            header,
            text="E I R E E",
            font=("Segoe UI", 40, "bold"),
            text_color=ACCENT
        ).pack()

        ctk.CTkLabel(
            header,
            text="Your Intelligent Digital Companion",
            font=("Segoe UI", 15),
            text_color=MUTED
        ).pack(pady=(0, 10))


        # Assistant Panel

        panel = ctk.CTkFrame(
            self,
            fg_color=PANEL,
            corner_radius=20,
            border_width=1,
            border_color=BORDER
        )

        panel.pack(fill="x", padx=30, pady=8)

        panel.grid_columnconfigure(0, weight=1)
        panel.grid_columnconfigure(1, weight=1)


        # Microphone Section

        mic_panel = ctk.CTkFrame(
            panel,
            fg_color="transparent"
        )

        mic_panel.grid(
            row=0,
            column=0,
            sticky="nsew",
            padx=15,
            pady=15
        )

        self.mic_button = ctk.CTkButton(
            mic_panel,
            text="🎙",
            width=105,
            height=105,
            corner_radius=52,
            font=("Segoe UI Emoji", 36),
            fg_color=PRIMARY,
            hover_color=HOVER,
            text_color="#FFFFFF",
            command=self.start_listening
        )

        self.mic_button.pack(pady=8)

        self.status = ctk.CTkLabel(
            mic_panel,
            text="Initializing EIREE...",
            font=("Segoe UI", 14),
            text_color=ACCENT
        )

        self.status.pack()

        ctk.CTkLabel(
            mic_panel,
            text="Tap the microphone to speak",
            font=("Segoe UI", 11),
            text_color=MUTED
        ).pack(pady=4)


        # Quick Commands

        quick_panel = ctk.CTkFrame(
            panel,
            fg_color="transparent"
        )

        quick_panel.grid(
            row=0,
            column=1,
            sticky="nsew",
            padx=15,
            pady=12
        )

        ctk.CTkLabel(
            quick_panel,
            text="QUICK COMMANDS",
            font=("Segoe UI", 12, "bold"),
            text_color=MUTED
        ).pack(pady=5)

        self.quick_buttons = []

        commands = {
            "Date and Time": "What time is it?",
            "Play Music": "Play some music",
            "Open Calculator": "Open calculator",
            "Tell Me a Joke": "Tell me a joke"
        }

        for label, command in commands.items():

            button = ctk.CTkButton(
                quick_panel,
                text=label,
                height=32,
                fg_color=SECONDARY,
                hover_color=SECONDARY_HOVER,
                text_color=TEXT,
                command=lambda c=command: self.submit(c)
            )

            button.pack(fill="x", pady=3)
            self.quick_buttons.append(button)


        # Conversation History

        ctk.CTkLabel(
            self,
            text="CONVERSATION",
            font=("Segoe UI", 12, "bold"),
            text_color=MUTED
        ).pack(anchor="w", padx=35, pady=(8, 0))

        self.chat = ctk.CTkTextbox(
            self,
            fg_color=PANEL,
            text_color=TEXT,
            corner_radius=15,
            border_width=1,
            border_color=BORDER,
            font=("Segoe UI", 15),
            wrap="word"
        )

        self.chat.pack(
            fill="both",
            expand=True,
            padx=30,
            pady=8
        )

        self.chat.configure(state="disabled")


        # Conversation Controls

        controls = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        controls.pack(fill="x", padx=30, pady=5)

        self.continue_button = ctk.CTkButton(
            controls,
            text="Continue Conversation",
            fg_color=PRIMARY,
            hover_color=HOVER,
            text_color="#FFFFFF",
            command=self.start_listening
        )

        self.continue_button.pack(
            side="left",
            expand=True,
            fill="x",
            padx=4
        )

        self.stop_button = ctk.CTkButton(
            controls,
            text="End Conversation",
            fg_color=SECONDARY,
            hover_color=SECONDARY_HOVER,
            text_color=TEXT,
            command=lambda: self.submit("stop")
        )

        self.stop_button.pack(
            side="left",
            expand=True,
            fill="x",
            padx=4
        )

        self.new_button = ctk.CTkButton(
            controls,
            text="New Session",
            fg_color=SECONDARY,
            hover_color=SECONDARY_HOVER,
            text_color=TEXT,
            command=self.new_session
        )

        self.new_button.pack(
            side="left",
            expand=True,
            fill="x",
            padx=4
        )


        # Text Input

        input_frame = ctk.CTkFrame(
            self,
            fg_color="transparent"
        )

        input_frame.pack(
            fill="x",
            padx=30,
            pady=10
        )

        self.entry = ctk.CTkEntry(
            input_frame,
            placeholder_text="Ask EIREE anything...",
            height=45,
            fg_color=PANEL,
            text_color=TEXT,
            placeholder_text_color=MUTED,
            border_color=BORDER,
            font=("Segoe UI", 15)
        )

        self.entry.pack(
            side="left",
            expand=True,
            fill="x",
            padx=(0, 10)
        )

        self.entry.bind(
            "<Return>",
            lambda event: self.send_command()
        )

        self.send_button = ctk.CTkButton(
            input_frame,
            text="Send",
            height=45,
            width=90,
            fg_color=PRIMARY,
            hover_color=HOVER,
            text_color="#FFFFFF",
            command=self.send_command
        )

        self.send_button.pack(side="right")


        # Voice Settings

        self.voice_enabled = ctk.BooleanVar(value=True)

        self.voice_switch = ctk.CTkSwitch(
            self,
            text="Voice Response",
            variable=self.voice_enabled,
            progress_color=PRIMARY,
            text_color=TEXT
        )

        self.voice_switch.pack(pady=5)


        # Footer

        ctk.CTkLabel(
            self,
            text="NLP  |  Machine Learning  |  Whisper  |  EIREE v1.0",
            text_color=MUTED,
            font=("Segoe UI", 11)
        ).pack(pady=8)


    # ==========================================
    # THEME MANAGEMENT
    # ==========================================

    def change_theme(self, mode):

        ctk.set_appearance_mode(mode.lower())


    # ==========================================
    # CONVERSATION DISPLAY
    # ==========================================

    def add_message(self, sender, message):

        self.chat.configure(state="normal")

        self.chat.insert(
            "end",
            f"{sender}: {message}\n\n"
        )

        self.chat.see("end")
        self.chat.configure(state="disabled")


    def set_busy(self, busy):

        self.busy = busy

        state = (
            "normal"
            if not busy and self.session_active
            else "disabled"
        )

        buttons = [
            self.mic_button,
            self.send_button,
            self.continue_button,
            self.stop_button
        ] + self.quick_buttons

        for button in buttons:
            button.configure(state=state)

        self.entry.configure(state=state)

        self.new_button.configure(
            state="disabled" if busy else "normal"
        )


    # ==========================================
    # VOICE RESPONSE
    # ==========================================

    def speak_safely(self, text, speak):

        if not speak:
            return

        try:

            self.events.put(
                ("status", "Speaking...")
            )

            self.voice.speak(text)

        except Exception as error:

            self.events.put(
                ("message", f"Voice unavailable: {error}")
            )


    # ==========================================
    # INTRODUCTION AND SESSION MANAGEMENT
    # ==========================================

    def introduce(self):

        self.session_active = True
        self.awaiting_confirmation = False

        message = (
            "Hello! I am EIREE, your intelligent AI voice "
            "assistant. I can open applications, search "
            "the web, answer supported questions and assist "
            "you with everyday tasks. "
            "How may I assist you today?"
        )

        self.add_message("EIREE", message)
        self.set_busy(True)

        threading.Thread(
            target=self.intro_worker,
            args=(message, self.voice_enabled.get()),
            daemon=True
        ).start()


    def intro_worker(self, message, speak):

        try:
            self.speak_safely(message, speak)

        finally:
            self.events.put(("done", None))


    def new_session(self):

        if self.busy:
            return

        self.chat.configure(state="normal")
        self.chat.delete("1.0", "end")
        self.chat.configure(state="disabled")

        self.introduce()


    # ==========================================
    # TEXT COMMAND INPUT
    # ==========================================

    def send_command(self):

        if self.busy or not self.session_active:
            return

        command = self.entry.get().strip()

        if not command:
            return

        self.entry.delete(0, "end")
        self.submit(command)


    def submit(self, command):

        if self.busy or not self.session_active:
            return

        self.add_message("You", command)
        self.set_busy(True)

        threading.Thread(
            target=self.handle_command,
            args=(command, self.voice_enabled.get()),
            daemon=True
        ).start()


    # ==========================================
    # SPEECH RECOGNITION
    # ==========================================

    def start_listening(self):

        if self.busy or not self.session_active:
            return

        self.set_busy(True)

        threading.Thread(
            target=self.handle_voice,
            args=(self.voice_enabled.get(),),
            daemon=True
        ).start()


    def handle_voice(self, speak):

        try:

            self.events.put(
                ("status", "Listening...")
            )

            command = self.voice.listen()

            if not command:

                self.events.put(
                    (
                        "message",
                        "No speech detected. Please try again."
                    )
                )

                self.events.put(("done", None))
                return

            self.events.put(("user", command))

            self.handle_command(command, speak)

        except Exception as error:

            self.events.put(
                ("message", f"Microphone error: {error}")
            )

            self.events.put(("done", None))


    # ==========================================
    # INTELLIGENT COMMAND PROCESSING
    # ==========================================

    def handle_command(self, command, speak):

        text = command.lower().strip(" .!?,")

        stop_commands = {
            "stop",
            "exit",
            "bye",
            "goodbye",
            "stop conversation",
            "end conversation"
        }

        negative_responses = {
            "no",
            "no thanks",
            "no thank you",
            "that's all",
            "nothing else"
        }

        continue_commands = {
            "yes",
            "continue",
            "sure",
            "yes please",
            "continue conversation"
        }

        listen_again = False

        try:

            # End Conversation

            if (
                text in stop_commands
                or (
                    self.awaiting_confirmation
                    and text in negative_responses
                )
            ):

                response = (
                    "Thank you for using EIREE. "
                    "Have a wonderful day!"
                )

                self.events.put(("message", response))

                self.speak_safely(response, speak)

                self.events.put(("end_session", None))

                return


            # Continue Conversation

            if text in continue_commands:

                self.awaiting_confirmation = False

                response = (
                    "Of course! How else can I assist you?"
                )

                self.events.put(("message", response))

                self.speak_safely(response, speak)

                listen_again = True

                return


            # Predict Intent

            self.awaiting_confirmation = False

            self.events.put(
                ("status", "Processing...")
            )

            result = self.backend.predict_intent(command)

            intent = result["intent"]

            response = self.actions.execute(
                intent,
                command
            )

            self.events.put(
                (
                    "message",
                    f"{response}\nIntent: {intent}"
                )
            )


            # Conversation Follow-up

            follow_up = (
                "Would you like to continue or stop?"
            )

            self.awaiting_confirmation = True

            self.events.put(
                ("message", follow_up)
            )

            self.speak_safely(
                response + " " + follow_up,
                speak
            )

        except Exception as error:

            self.events.put(
                ("message", f"Error: {error}")
            )

        finally:

            self.events.put(("done", None))

            if listen_again:
                self.events.put(("listen_again", None))


    # ==========================================
    # THREAD-SAFE GUI EVENT PROCESSING
    # ==========================================

    def process_events(self):

        try:

            while True:

                event, value = self.events.get_nowait()

                if event == "status":

                    self.status.configure(text=value)

                elif event == "message":

                    self.add_message("EIREE", value)

                elif event == "user":

                    self.add_message("You", value)

                elif event == "end_session":

                    self.session_active = False
                    self.awaiting_confirmation = False

                elif event == "done":

                    self.set_busy(False)

                    if not self.session_active:

                        status = "Session ended"

                    elif self.awaiting_confirmation:

                        status = "Continue or stop?"

                    else:

                        status = "Ready to assist"

                    self.status.configure(text=status)

                elif event == "listen_again":

                    self.after(
                        200,
                        self.start_listening
                    )

        except queue.Empty:
            pass

        self.after(100, self.process_events)


# ==========================================
# APPLICATION ENTRY POINT
# ==========================================

if __name__ == "__main__":

    app = EireeApp()
    app.mainloop()
