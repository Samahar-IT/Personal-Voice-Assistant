import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

# Initialize engine
engine = pyttsx3.init()

def speak(text):
    print("Bot:", text)   # IMPORTANT (console mein bhi show hoga)
    engine.say(text)
    engine.runAndWait()

def take_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        command = r.recognize_google(audio)
        print("You said:", command)
        return command.lower()
    except:
        return ""

def run_assistant():
    speak("Hello Samahar, how can I help you?")

    while True:
        command = take_command()

        if "time" in command:
            time = datetime.datetime.now().strftime("%H:%M")
            speak("Current time is " + time)

        elif "google" in command:
            speak("Opening Google")
            webbrowser.open("https://google.com")

        elif "youtube" in command:
            speak("Opening YouTube")
            webbrowser.open("https://youtube.com")

        elif "exit" in command:
            speak("Goodbye!")
            break

        else:
            speak("Sorry, I did not understand")

run_assistant()