import os
import threading
import tkinter as tk
from tkinter import ttk
from gtts import gTTS
import speech_recognition as sr
from playsound import playsound
from deep_translator import GoogleTranslator

# -----------------------------
# WINDOW SETUP
# -----------------------------
win = tk.Tk()
win.geometry("700x500")
win.title("Real-Time Voice Translator (Modified Version)")

# -----------------------------
# TEXT BOXES
# -----------------------------
input_label = tk.Label(win, text="Recognized Speech")
input_label.pack()

input_text = tk.Text(win, height=6, width=60)
input_text.pack()

output_label = tk.Label(win, text="Translated Text")
output_label.pack()

output_text = tk.Text(win, height=6, width=60)
output_text.pack()

status_label = tk.Label(win, text="Status: Idle", fg="blue")
status_label.pack(pady=5)

# -----------------------------
# LANGUAGE LIST
# -----------------------------
language_codes = {
    "English": "en",
    "Hindi": "hi",
    "Spanish": "es",
    "French": "fr",
    "German": "de",
    "Japanese": "ja",
    "Chinese": "zh-CN",
    "Tamil": "ta",
    "Telugu": "te"
}

language_names = list(language_codes.keys())

# Output language selector
output_lang_label = tk.Label(win, text="Select Output Language")
output_lang_label.pack()

output_lang = ttk.Combobox(win, values=language_names)
output_lang.set("English")
output_lang.pack()

# -----------------------------
# GLOBAL FLAG
# -----------------------------
keep_running = False

# -----------------------------
# TRANSLATION FUNCTION
# -----------------------------
def update_translation():
    global keep_running

    recognizer = sr.Recognizer()

    while keep_running:

        with sr.Microphone() as source:
            status_label.config(text="Status: Listening...", fg="green")

            audio = recognizer.listen(source)

            try:
                speech_text = recognizer.recognize_google(audio)

                input_text.insert(tk.END, speech_text + "\n")

                if speech_text.lower() in ["exit", "stop"]:
                    keep_running = False
                    break

                target_language = language_codes[output_lang.get()]

                # automatic language detection
                translated_text = GoogleTranslator(
                    source="auto",
                    target=target_language
                ).translate(speech_text)

                output_text.insert(tk.END, translated_text + "\n")

                # Save history
                with open("history.txt", "a", encoding="utf-8") as f:
                    f.write(f"{speech_text} -> {translated_text}\n")

                # Convert to speech
                voice = gTTS(translated_text, lang=target_language)
                voice.save("voice.mp3")

                playsound("voice.mp3")
                os.remove("voice.mp3")

            except Exception:
                output_text.insert(tk.END, "Could not understand audio\n")

    status_label.config(text="Status: Stopped", fg="red")

# -----------------------------
# BUTTON FUNCTIONS
# -----------------------------
def run_translator():
    global keep_running

    if not keep_running:
        keep_running = True
        thread = threading.Thread(target=update_translation)
        thread.start()

def stop_translator():
    global keep_running
    keep_running = False

# -----------------------------
# BUTTONS
# -----------------------------
run_button = tk.Button(win, text="Start Translation", command=run_translator)
run_button.pack(pady=5)

stop_button = tk.Button(win, text="Stop Translation", command=stop_translator)
stop_button.pack(pady=5)

# -----------------------------
# START GUI
# -----------------------------
win.mainloop()