from kivy.app import App
from kivy.uix.image import Image
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.screenmanager import ScreenManager, Screen

class Main(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.text_input1 = TextInput(hint_text='Enter your weight in kg', multiline=False,size_hint_y = 0.8,font_size=20)
        self.text_input2 = TextInput(hint_text = "Enter your height in m", multiline = False,size_hint_y = 0.8,font_size=20)
        self.button = Button(text = "Calculate BMI")
        self.button.bind(on_press = self.calculate) 
        self.result_label = Label(text = "Your BMI will be displayed here",font_size = 30)
        layout = BoxLayout(orientation = 'vertical', padding = 50, spacing = 10)
        img = Image(source = 'BMI.png')
        layout.add_widget(img)
        layout.add_widget(self.result_label)
        layout.add_widget(self.text_input1)
        layout.add_widget(self.text_input2)
        layout.add_widget(self.button)

        self.add_widget(layout)
    
    def calculate(self,inc):
        try :
            weight = float(self.text_input1.text)
            height = float(self.text_input2.text)
            self.bmi = weight / (height ** 2)
            self.result_label.text = f"BMI: {self.bmi:.1f}"
            self.button.text = "Click to See Result"
            self.button.bind(on_press = self.go_to_nextScreen)
            self.text_input1.disabled = True
            self.text_input2.disabled = True
        
        except :
            self.result_label.text = "An error occured ! Please Try Again"
    
    def go_to_nextScreen(self,inc):
        self.manager.current = 'result'

class Result(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.button = Button()
        self.button.text = "Recalculate"
        self.button.bind(on_press = self.go_back)
        layout = BoxLayout(orientation = 'vertical', padding = 50, spacing = 10)
        img = Image(source ='BMI_Range.png')
        self.label = Label()

        layout.add_widget(img)
        layout.add_widget(self.label)
        layout.add_widget(self.button)
        self.add_widget(layout)

        
    def on_pre_enter(self, *args):
        """This will be called just before the screen is displayed. Due to on_pre_enter"""
        main_screen = self.manager.get_screen('main')
        bmi_value = main_screen.bmi

        bmi_ranges = {
            "Underweight": lambda x: x < 18.5,
            "Normal weight": lambda x: 18.5 <= x < 25,
            "Overweight": lambda x: 25 <= x < 30,
            "Obese": lambda x: x >= 30   # goes to infinity
        }

        category = next(
            (label for label, check in bmi_ranges.items() if check(bmi_value)),
            "Invalid BMI"
        )

        self.label.text = f"Your BMI: {bmi_value:.1f}\nCategory: {category}"

    
    
    
    
    
    
    def go_back(self,inc):
        
        # re-enabling the text input
        main_screen = self.manager.get_screen('main')
        main_screen.text_input1.text = ""
        main_screen.text_input2.text = ""
        main_screen.text_input1.disabled = False
        main_screen.text_input2.disabled = False
        main_screen.result_label.text = "Your BMI will be displayed here"
        main_screen.button.text = "Calculate BMI"

        main_screen.button.unbind(on_press=main_screen.go_to_nextScreen)
        main_screen.button.bind(on_press=main_screen.calculate)
        self.manager.current = 'main'
        



class Body_Mass_Index(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(Main(name='main'))
        sm.add_widget(Result(name='result'))
        return sm

if __name__ == '__main__':
    Body_Mass_Index().run()