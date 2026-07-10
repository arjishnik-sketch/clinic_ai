import asyncio
import threading
import tkinter as tk
from tkinter.scrolledtext import ScrolledText

from app.audio import MicrophoneRecorder
from app.engine import IntentEngine
from app.stt.transcriber import Transcriber
from app.tts.piper import PiperTTS


class ClinicWindow:

        

    def __init__(self):

       
        self.root = tk.Tk()

        self.root.title("Clinic AI Receptionist")

        self.root.geometry("700x550")

        self.recorder = MicrophoneRecorder()
        self.transcriber = Transcriber()
        self.engine = IntentEngine()
        self.tts = PiperTTS()


        button_frame = tk.Frame(self.root)

        button_frame.pack(pady=10)

        title = tk.Label(
            self.root,
            text="🏥 Clinic AI Receptionist",
            font=("Arial", 18, "bold"),
        )

        title.pack(pady=10)
        
        self.listen_button = tk.Button(
            button_frame,
            text="🎤 Start Listening",
            command=self.start_listening,
            width=18,
            font=("Arial", 11),
        )

        self.listen_button.grid(row=0, column=0, padx=5)

        self.retry_button = tk.Button(
            button_frame,
            text="🔄 Retry",
            command=self.start_listening,
            width=12,
            font=("Arial", 11),
        )

        self.retry_button.grid(row=0, column=1, padx=5)

        self.clear_button = tk.Button(
            self.root,
            text="🗑 Clear",
            command=self.clear_screen,
            font=("Arial", 11),
        )

        self.clear_button.pack()

        tk.Label(
            self.root,
            text="Transcript",
            font=("Arial", 11, "bold"),
        ).pack()

        self.transcript_box = ScrolledText(
            self.root,
            height=8,
            width=80,
        )

        self.transcript_box.pack(padx=10, pady=5)

        tk.Label(
            self.root,
            text="Assistant",
            font=("Arial", 11, "bold"),
        ).pack()

        self.reply_box = ScrolledText(
            self.root,
            height=8,
            width=80,
        )

        self.reply_box.pack(padx=10, pady=5)

        self.status = tk.Label(
            self.root,
            text="🟢 Ready",
            fg="green",
        )

        self.status.pack(pady=10)
        
    def clear_screen(self):

        self.transcript_box.delete("1.0", tk.END)

        self.reply_box.delete("1.0", tk.END)

        self.update_status(
            "🟢 Ready",
            "green",
        )

    def disable_button(self):

        self.listen_button.config(state="disabled")
        self.retry_button.config(state="disabled")
        self.clear_button.config(state="disabled")


    def enable_button(self):

        self.listen_button.config(state="normal")
        self.retry_button.config(state="normal")
        self.clear_button.config(state="normal")

    def update_status(self, text, color):

        self.status.config(
            text=text,
            fg=color,
        )

    def start_listening(self):

        thread = threading.Thread(
            target=self.listen,
            daemon=True,
        )

        thread.start()

    def listen(self):

        self.root.after(
            0,
            lambda: self.update_status(
                "🎤 Listening...",
                "orange",
            ),
        )

        self.root.after(
            0,
            self.disable_button,
        )

        audio = self.recorder.record_until_silence()
        
        self.root.after(
            0,
            lambda: self.update_status(
                "🧠 Transcribing...",
                "blue",
            ),
        )

        transcript = self.transcriber.transcribe_bytes(audio)

        print("\n========== RAW TRANSCRIPT ==========")
        print(repr(transcript))
        print("====================================\n")
        
        self.root.after(
            0,
            lambda: self.update_status(
                "🤖 Understanding...",
                "blue",
            ),
        )
        
        self.root.after(
            0,
            lambda: self.update_transcript(transcript)
        )

        result = asyncio.run(
            self.engine.process_text(transcript)
        )

        self.root.after(
            0,
            lambda: self.update_status(
                "📅 Checking availability...",
                "blue",
            ),
        )
                
        print("\n========== ENGINE RESULT ==========")
        print(result)
        print("===================================\n")

        if result["status"] == "completed":

            reply = result["response"]

        else:

            reply = result["question"]

        self.root.after(
            0,
            lambda: self.update_reply(reply)
        )

        threading.Thread(
            target=self.tts.speak,
            args=(reply,),
            daemon=True,
        ).start()

        self.root.after(
            0,
            lambda: self.update_status(
                "🟢 Ready",
                "green",
            ),
        )
        self.root.after(
            0,
            self.enable_button,
        )

    def update_transcript(self, text):

        self.transcript_box.delete("1.0", tk.END)
        self.transcript_box.insert(tk.END, text)


    def update_reply(self, text):

        self.reply_box.delete("1.0", tk.END)
        self.reply_box.insert(tk.END, text)

    def run(self):

        self.root.mainloop()


def run_app():

    ClinicWindow().run()