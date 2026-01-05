# strategy.py
class Transport:
    def travel(self):
        pass

class Car(Transport):
    def travel(self):
        return "Traveling by car"

class Bus(Transport):
    def travel(self):
        return "Traveling by bus"

class Traveler:
    def __init__(self):
        self.transport = None
    
    def set_transport(self, transport):
        self.transport = transport
    
    def travel(self):
        return self.transport.travel()

if __name__ == "__main__":
    traveler = Traveler()
    
    traveler.set_transport(Car())
    print(traveler.travel())
    
    traveler.set_transport(Bus())
    print(traveler.travel())
    