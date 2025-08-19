from kivy.app import App
from kivy.uix.image import Image
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.screenmanager import ScreenManager, Screen

class Body_Mass_Index(App):
    def build(self):
        self.text_input1 = TextInput(hint_text='Enter your weight in kg', multiline=False,size_hint_y = 0.8,font_size=20)
        self.text_input2 = TextInput(hint_text = "Enter your height in m", multiline = False,size_hint_y = 0.8,font_size=20)
        self.button = Button(text = "Calculate BMI")
        self.button.bind(on_press = self.calculate) 
        self.result_label = Label(text = "Your BMI will be displayed here",color="#2BFF35",font_size = 30)
        layout = BoxLayout(orientation = 'vertical', padding = 50, spacing = 10)
        img = Image(source = 'BMI.png')
        layout.add_widget(img)
        layout.add_widget(self.result_label)
        layout.add_widget(self.text_input1)
        layout.add_widget(self.text_input2)
        layout.add_widget(self.button)

        return layout
    
    def calculate(self,inc):
        try :
            weight = float(self.text_input1.text)
            height = float(self.text_input2.text)
            bmi = weight / (height ** 2)
            self.result_label.text = f"BMI: {bmi:.1f}"
            self.button.text = "Click to See Result"
            self.button.bind(on_press = self.BMI_Classification)
            self.text_input1.disabled = True
            self.text_input2.disabled = True
        
        except :
            self.result_label.text = "An error occured ! Please Try Again"
    
    def BMI_Classification(self,inc):
        pass


if __name__ == '__main__':
    Body_Mass_Index().run()
