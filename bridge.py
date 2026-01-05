# bridge.py
class Color:
    def fill(self):
        pass

class Red(Color):
    def fill(self):
        return "Red color"

class Blue(Color):
    def fill(self):
        return "Blue color"

class Shape:
    def __init__(self, color):
        self.color = color
    
    def draw(self):
        return f"Drawing shape with {self.color.fill()}"

if __name__ == "__main__":
    red = Red()
    blue = Blue()
    
    shape1 = Shape(red)
    shape2 = Shape(blue)
    
    print(shape1.draw())
    print(shape2.draw())
    