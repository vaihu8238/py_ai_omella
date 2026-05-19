import pyttsx3
import subprocess

engine = pyttsx3.init()

question = input("Ask something: ")

result = subprocess.run(
    ["C:\\Users\\Vaibhavi\\AppData\\Local\\Programs\\Ollama\\ollama.exe", "run", "llama3", question],
    capture_output=True,
    text=True
)

answer = result.stdout
print("AI:", answer)

engine.say(answer)
engine.runAndWait()