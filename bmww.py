from abc import ABC,abstractmethod
class car(ABC):
    def move(self):
        pass
class bmw(car):
    def move(self):
        print("i can drive")

class ferrari(car):
    def move(self):
        print("i have speed")



R=bmw()
R.move()


R=ferrari()
R.move()









