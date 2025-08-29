This is my submission for the PLP Python Week 5
July 2025 Cohort VII


Object Oriented Programming, OOP.



INSTRUCTION:

Assignment 1: Design Your Own Class! 🏗️
Create a class representing anything you like (a Smartphone, Book, or even a Superhero!).
Add attributes and methods to bring the class to life!
Use constructors to initialize each object with unique values.
Add an inheritance layer to explore polymorphism or encapsulation.


Activity 2: Polymorphism Challenge! 🎭
Create a program that includes animals or vehicles with the same action (like move()). 
However, make each class define move() differently (for example, Car.move() prints "Driving" 🚗, while Plane.move() prints "Flying" ✈️).




For the Smartphone Class;

I created a "Smartphone" class that inherits from a "Device" base class.

Features:
- Attributes: `brand`, `model`, `storage`, `battery`
- Methods: 
 - `call(contact)` - simulates calling a contact  
 - `charge(percent)` - increases battery life  
 - `__str__()` - prints phone details  

Shows - inheritance, encapsulation, and object initialization.

See sample output;
Vivo y93c | Storage: 128GB | Battery: 80%
Calling Gideon from Vivo y93c...
Battery charged to 95%
Tecno C10 | Storage: 256GB | Battery: 50%



For the polymorphism - animal;
I implemented "Animal polymorphism" with `Dog`, `Bird`, and `Fish` classes.  
Each overrides the `move()` method:
- `Dog.move()` - prints `"Dog is running"`
- `Bird.move()` - prints `"Bird is flying"`
- `Fish.move()` - prints `"Fish is swimming"`

Demonstrates polymorphism in action.

See sample Output:
Dog is running
Bird is flying
Fish is swimming