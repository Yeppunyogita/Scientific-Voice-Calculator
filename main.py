
import speech_recognition as sr
import pyttsx3
import math


engine = pyttsx3.init()


voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

engine.setProperty('rate', 170)


def speak(text):
    print("Calculator:", text)
    engine.say(text)
    engine.runAndWait()


def take_command():

    recognizer = sr.Recognizer()

    with sr.Microphone() as source:

        print("\nListening...")
        recognizer.adjust_for_ambient_noise(source)

        audio = recognizer.listen(source)

    try:
        print("Recognizing...")

        command = recognizer.recognize_google(audio)
        command = command.lower()

        print("You said:", command)

        return command

    except Exception as e:

        print("Error:", e)

        speak("Sorry, I could not understand.")

        return ""



def calculate(command):

    try:

       
        command = command.replace("+", " plus ")
        command = command.replace("-", " minus ")
        command = command.replace("*", " multiply ")
        command = command.replace("x", " multiply ")
        command = command.replace("/", " divide ")

        
        command = command.strip()

       

        if "plus" in command:

            numbers = command.split("plus")

            result = float(numbers[0]) + float(numbers[1])

        

        elif "minus" in command:

            numbers = command.split("minus")

            result = float(numbers[0]) - float(numbers[1])

        
        elif "multiply" in command:

            numbers = command.split("multiply")

            result = float(numbers[0]) * float(numbers[1])

        

        elif "divide" in command:

            numbers = command.split("divide")

            result = float(numbers[0]) / float(numbers[1])

        

        elif "square root" in command:

            number = float(command.replace("square root", ""))

            result = math.sqrt(number)

        
        elif "power" in command:

            numbers = command.split("power")

            result = float(numbers[0]) ** float(numbers[1])

        

        elif "sin" in command:

            number = float(command.replace("sin", ""))

            result = math.sin(math.radians(number))

        

        elif "cos" in command:

            number = float(command.replace("cos", ""))

            result = math.cos(math.radians(number))

        

        elif "tan" in command:

            number = float(command.replace("tan", ""))

            result = math.tan(math.radians(number))

        

        elif "log" in command:

            number = float(command.replace("log", ""))

            result = math.log10(number)

        

        elif "factorial" in command:

            number = int(command.replace("factorial", ""))

            result = math.factorial(number)

        

        elif "exit" in command or "stop" in command:

            speak("Calculator stopped.")

            return False

        

        else:

            speak("Operation not supported.")

            return True

        

        speak(f"The result is {result}")

    except Exception as e:

        print("Calculation Error:", e)

        speak("Error in calculation.")

    return True


# Main Program

speak("Scientific Voice Calculator Started")


while True:

    command = take_command()

    if command == "":
        continue

    status = calculate(command)

    if status == False:
        break