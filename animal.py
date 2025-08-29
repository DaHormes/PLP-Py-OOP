# Activity 2: Polymorphism for Animal

class Animal:
    def move(self):
        raise NotImplementedError("Subclass must implement abstract method")


class Dog(Animal):
    def move(self):
        print("Dog is running")


class Bird(Animal):
    def move(self):
        print("Bird is flying")


class Fish(Animal):
    def move(self):
        print("Fish is swimming")


# Example usage
animals = [Dog(), Bird(), Fish()]

for animal in animals:
    animal.move()
