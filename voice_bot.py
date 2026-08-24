from google import genai
from gtts import gTTS
import os

client = genai.Client(api_key="put your api key here")

MODEL = "gemini-3.6-flash"

response = client.models.generate_content(
    model=MODEL,
    contents="hi"
)

print(response.text)

while True:
    txt = input("prompt: ")

    if txt.lower() in ["exit", "quit"]:
        break

    response = client.models.generate_content(
        model=MODEL,
        contents=txt
    )

    print(response.text)

    audio = gTTS(
        text=response.text,
        lang="en",
        slow=False
    )
    audio.save("voice.mp3")
    os.system("start voice.mp3")

