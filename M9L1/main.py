import pyttsx3


def speak(text: str):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    engine.stop()


while True:
    input_text = input(
        "Lütfen bir metin girin (çıkmak için 'çık' yazın): "
    ).strip()

    if not input_text:
        continue

    if input_text.lower() == "çık":
        speak("Program sonlandırılıyor.")
        break

    speak(input_text)