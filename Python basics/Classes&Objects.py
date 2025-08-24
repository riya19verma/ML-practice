class car:
    pass
tata = car()
for i in dir(tata):
    print(i)

# Instance variable and methods
class Dog:
    # constructor
    def __init__(self,name,age): # this 'self' word is not fixed we can use anything other than
        #this, but this is default
        self.name = name
        self.age = age
    
# Create objects
dog1 = Dog("Buddy",3)
print(dog1)
print(dog1.name)
print(dog1.age)

# Defining a class with instance methods
class Dog:
    #constructor
    def __init__(self,name,age):
        self.name = name
        self.age = age

    # instance method
    def bark(self):
        print(f"{self.name} says Woof!")

#object
dog1 = Dog("Buddy",3)
dog1.bark()


# Modelling a bank account

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    # instance method
    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited {amount}. New balance is {self.balance}.")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds.")
        else:
            self.balance -= amount
            print(f"Withdrew {amount}. New balance is {self.balance}.")

    def get_balance(self):
        return self.balance
    
acc1 = BankAccount("Alice", 1000)
acc1.deposit(500)
print(f"Account owner: {acc1.owner}")
print(f"Account balance: {acc1.get_balance()}")


# INHERITANCE

#parent class
class Car:
    def __init__(self, windows, doors, engineType):
        self.windows = windows
        self.doors = doors
        self.engineType = engineType

    def drive(self):
        print(f"The {self.engineType} car with {self.windows} windows and {self.doors} doors is driving.")
    
car1 = Car(4, 4, "petrol")
car1.drive()

# child class
class Tesla(Car):
    def __init__(self, windows, doors, engineType, is_selfDriving):
        #super() -> We are calling parent method to child class
        super().__init__(windows, doors, engineType)
        self.is_selfDriving = is_selfDriving

    def drive(self):
        if self.is_selfDriving:
            print(f"The self-driving Tesla with {self.windows} windows and {self.doors} doors is driving itself.")
        else:
            super().drive()

tesla1 = Tesla(4, 4, "electric", True)
tesla1.drive()
bmw1 = Tesla(4, 4, "electric", False)
bmw1.drive()

#multiple inheritance

# Base class 1
class Animal:
    def __init__(self, name):
        self.name = name
    
    def speak(self):
        print(f"{self.name} makes a sound.")

# Base class 2
class Pet():
    def __init__(self, owner):
        self.owner = owner

# Derived class
class Dog(Animal, Pet):
    def __init__(self, name, owner, breed):
        # cannot use super() as more than 1 parent class
        Animal.__init__(self, name)
        Pet.__init__(self, owner)
        self.breed = breed
    # This func given more importance than parent class func
    def speak(self):
        print(f"{self.name} barks.")

    def describe(self):
        print(f"{self.name} is a {self.breed} and belongs to {self.owner}.")

dog = Dog("Buddy", "Alice", "Golden Retriever")
dog.speak()
dog.describe()


# POLYMORPHISM
# This allows objects of different classes to be treated as objects of a common superclass.
# Provides a way to perform a single action in different forms.
# It is achieved through method overriding and interfaces.

# Method Overriding
# This allows a subclass to provide a specific implementation of a method that is already defined in its superclass.

class Cat(Animal):
    def __init__(self, name, age):
        super().__init__(name)
        self.age = age

    def speak(self):
        print(f"{self.name} says Meow!")

# Function that demonstrates polymorphism

def animal_sound(animal):
    animal.speak()

cat = Cat("Whiskers", 2)
animal_sound(cat)

# Polymorphism wiht Functions and Methods

#base class
class Shape:
    def area(self):
        print("Area of shape")

# Derived class
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

# Derived class
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius

# Function that demonstrates polymorphism
def print_area(shape):
    print(f"The area is: {shape.area()}")

rect = Rectangle(10, 5)
circ = Circle(7)

print_area(rect)
print_area(circ)

# Polymorphism with abstract base class
# Abstract Base Classes are used to define common methods for a group of related objects.
# They can enforce that classes implement particular methods, promoting consistency across
# different implementations.

from abc import ABC, abstractmethod

# Define abstract class
class Vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        pass  # Abstract method (must be implemented in subclasses)

# Derived Class 1
class Car(Vehicle):
    def start_engine(self):
        print("Car engine started.")

# Derived Class 2
class Truck(Vehicle):
    def start_engine(self):
        print("Truck engine started.")

# Function to start any vehicle
def start_vehicle(vehicle: Vehicle):
    vehicle.start_engine()

# Create objects of Car and Truck
car = Car()
truck = Truck()

start_vehicle(car)
start_vehicle(truck)


# ENCAPSULATION
# Encapsulation is the concept of wrapping data(variables) and methods(functions) within a single unit, typically a class.
# It restricts direct access to some of the object's components, which can prevent the accidental modification of data.

# Encapsulation using getter and setter methods

class Person:
    def __init__(self, name, age):
        self.name = name # public var
        self.age = age # public var

class PersonPVT:
    def __init__(self, name, age):
        self.__name = name # private var
        self.__age = age # private var

    # Getter for Name
    def get_name(self):
        return self.__name

    # Setter for Name
    def set_name(self, name):
        self.__name = name

    # Getter for Age
    def get_age(self):
        return self.__age

    # Setter for Age
    def set_age(self, age):
        if age > 0:
            self.__age = age
        else:
            print("Invalid age. Age must be positive.")
