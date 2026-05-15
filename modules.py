# from pypdf import PdfReader

# reader = PdfReader("Career_Roadmap_After_12th_SC_PCM.pdf")
# all_text = ""

# for page in reader.pages:
#     all_text += page.extract_text() + "\n"

# print(all_text)

import pyttsx3

engine = pyttsx3.init()
engine.say("Hello, I am your AI assistant")
engine.runAndWait()