from abc import ABC, abstractmethod
import platform

class Button(ABC):
    @abstractmethod
    def paint(self): pass

class Checkbox(ABC):
    @abstractmethod
    def paint(self): pass

class WinButton(Button):
    def paint(self): return "[Win Button] OK"

class WinCheckbox(Checkbox):
    def paint(self): return "[Win Checkbox] [v]"

class MacButton(Button):
    def paint(self): return "[Mac Button] (O)"

class MacCheckbox(Checkbox):
    def paint(self): return "[Mac Checkbox] [x]"

class GUIFactory(ABC):
    @abstractmethod
    def create_button(self) -> Button: pass
    @abstractmethod
    def create_checkbox(self) -> Checkbox: pass

class WinFactory(GUIFactory):
    def create_button(self): return WinButton()
    def create_checkbox(self): return WinCheckbox()

class MacFactory(GUIFactory):
    def create_button(self): return MacButton()
    def create_checkbox(self): return MacCheckbox()

class Application:
    def __init__(self, factory: GUIFactory):
        self.button = factory.create_button()
        self.checkbox = factory.create_checkbox()

    def run(self):
        print(f"Отрисовка: {self.button.paint()} и {self.checkbox.paint()}")

if __name__ == "__main__":
    os_name = platform.system().lower()
    
    if "darwin" in os_name:
        factory = MacFactory()
    else:
        factory = WinFactory() 

    app = Application(factory)
    app.run()