from abc import ABC,abstractmethod
class Animal(ABC):
    @abstractmethod
    def sound(self):
        pass
    def move(self):
        pass
class human(Animal):
    def move(self):
        print("I can walk and run")
    def sound(self):
        print("I can speak")
class snake(Animal):
    def move(self):
        print("I can crawl")
    def sound(self):
        print("I can hiss")
class dog(Animal):
    def move(self):
        print("I can walk and run")
    def sound(self):
        print("I can bark")
class lion(Animal):
    def move(self):
        print("I can roar and run")
    def sound(self):
        print("I can roar")
class cat(Animal):
    def move(self):
        print("I can walk and run")
    def sound(self):
        print("I can meow")
