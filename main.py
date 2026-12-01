
import os
import requests
from kivy.app import App
from kivy.lang import Builder
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.clock import Clock

KV = """
BoxLayout:
    orientation: 'vertical'
    padding: 12
    spacing: 10

    Label:
        text: 'ALICIA AI'
        font_size: '30sp'
        size_hint_y: None
        height: '55dp'
        bold: True

    TextInput:
        id: api_key
        hint_text: 'Gemini API Key'
        password: True
        multiline: False
        size_hint_y: None
        height: '48dp'

    ScrollView:
        Label:
            id: chat
            text: 'Namaste! Main ALICIA hoon.\\nAapse milkar achha laga!'
            size_hint_y: None
            height: self.texture_size[1]
            text_size: self.width, None

    TextInput:
        id: message
        hint_text: 'ALICIA se kuch poochiye...'
        multiline: False
        size_hint_y: None
        height: '50dp'

    Button:
        text: 'SEND'
        size_hint_y: None
        height: '50dp'
        on_release: app.send_message()
"""

class AliciaApp(App):

    def build(self):
        self.title = "ALICIA AI"
        return Builder.load_string(KV)

    def send_message(self):
        key = self.root.ids.api_key.text.strip()
        question = self.root.ids.message.text.strip()

        if not key or not question:
            self.root.ids.chat.text += "\\n\\nALICIA: API Key aur message bhariye."
            return

        self.root.ids.chat.text += "\\n\\nYou: " + question
        self.root.ids.message.text = ""

        self.root.ids.chat.text += "\\nALICIA: Soch rahi hoon..."

        Clock.schedule_once(
            lambda dt: self.ask_gemini(key, question), 0.1
        )

    def ask_gemini(self, key, question):
        try:
            url = (
                "https://generativelanguage.googleapis.com/"
                "v1beta/models/gemini-2.5-flash:generateContent"
            )

            response = requests.post(
                url,
                headers={"x-goog-api-key": key},
                json={
                    "systemInstruction": {
                        "parts": [{
                            "text": "Your name is ALICIA. "
                            "Answer in friendly Hindi or Bhojpuri."
                        }]
                    },
                    "contents": [{
                        "parts": [{"text": question}]
                    }]
                },
                timeout=60
            )

            response.raise_for_status()
            data = response.json()

            answer = data["candidates"][0]["content"]["parts"][0]["text"]

        except Exception as e:
            answer = "Error: " + str(e)

        self.root.ids.chat.text += "\\n\\nALICIA: " + answer

if __name__ == "__main__":
    AliciaApp().run()
