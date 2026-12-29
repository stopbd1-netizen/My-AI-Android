from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.core.window import Window

Window.clearcolor = (0.04, 0.04, 0.08, 1)

class MyAI(App):
    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=15,
            spacing=12
        )

        title = Label(
            text="MY AI ASSISTANT",
            font_size=26,
            bold=True,
            size_hint_y=0.18
        )
        layout.add_widget(title)

        self.output = Label(
            text="স্বাগতম! আমি তোমার AI Assistant.",
            font_size=18
        )
        layout.add_widget(self.output)

        self.message = TextInput(
            hint_text="এখানে কিছু লিখুন...",
            size_hint_y=0.18,
            multiline=False
        )
        layout.add_widget(self.message)

        chat = Button(text="AI CHAT", size_hint_y=0.15)
        chat.bind(on_press=self.chat)
        layout.add_widget(chat)

        voice = Button(text="TEXT TO VOICE", size_hint_y=0.15)
        voice.bind(on_press=self.voice)
        layout.add_widget(voice)

        video = Button(text="TEXT TO VIDEO", size_hint_y=0.15)
        video.bind(on_press=self.video)
        layout.add_widget(video)

        return layout

    def chat(self, instance):
        self.output.text = "AI Chat সংযোগ করা হবে।"

    def voice(self, instance):
        self.output.text = "Voice Generator সংযোগ করা হবে।"

    def video(self, instance):
        self.output.text = "Video Generator সংযোগ করা হবে।"

MyAI().run()
