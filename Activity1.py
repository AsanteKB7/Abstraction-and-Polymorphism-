from abc import ABC,abstractmethod
class AbstractClass(ABC):
    def school(self,grade):
        print("I am in grade",grade)
    @abstractmethod
    def abstract_method(self):
        print('My name is Kofi')
class ConcreteClass(AbstractClass):
    def abstract_method(self):
        print("My friends call me Aj")
kwl=ConcreteClass()
kwl.abstract_method()
kwl.school(10)
