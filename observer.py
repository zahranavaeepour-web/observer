from abc import ABC,abstractmethod
class ComponentBase(ABC):
    @staticmethod
    @abstractmethod
    def update():
        pass

class Component1(ComponentBase):
    @staticmethod
    def update():
        print("Component1 updated.")

class Component2(ComponentBase):
    @staticmethod
    def update():
        print("Component2 updated.")

