class Person:
    def __init__(self, name=None, age=0, hobby=None):
        self.name = name
        self._age = age
        self.hobby = hobby
    def get_age(self):
        return self._age
    def set_age(self, age):
        if age < 0:
            print('возраст не может быть отрицательным')
        else:
            self._age = age
person1 = Person('Алтынай', 20)
print(person1.get_age())
person1.set_age(25)
print(person1.get_age())
person1.set_age(-5)

#2
class Animal:
    def __init__(self, name):
        self.name = name
    def speak(self):
        return 'Im an animal'
    def __str__(self):
        return f'{self.name} {self.speak()}'
class Dog(Animal):
    def speak(self):
        return 'Woof'
class Cat(Animal):
    def speak(self):
        return 'Meow'
dog = Dog('Buddy')
cat = Cat('Kitty')
print(dog)
print(cat)

#3
class Vehicle:
    def move(self):
        return 'Vehicle is moving'
class Car(Vehicle):
    def move(self):
        return 'Car is driving'
class Bicycle(Vehicle):
    def move(self):
        return 'Bicycle is pedaling'
def move(vehicle):
    return vehicle.move()
car = Car()
bike = Bicycle()
print(move(car))
print(move(bike))

#4
from abc import ABC, abstractmethod
class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
rect = Rectangle(10, 5)
print(rect.area())
#не смог реализовать радиус