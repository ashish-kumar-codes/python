import pyttsx3

text_to_speak = "Hello, this is a test of offline text to speech in Python."

# Initialize the TTS engine
engine = pyttsx3.init()

# Set properties (optional)
# You can change voice, speed, volume, etc.
# voices = engine.getProperty('voices')
# engine.setProperty('voice', voices[1].id) # Change to a different voice
# engine.setProperty('rate', 150) # Speed of speech (words per minute)

# Convert text to speech and speak
engine.say(text_to_speak)
engine.runAndWait() # Wait for the speech to finish