# Assignment 1 – Object-Oriented Programming

This project demonstrates **Object-Oriented Programming (OOP)** concepts in Python through two activities.  
It covers **classes, objects, constructors, inheritance, polymorphism, and encapsulation**.

---

## 📘 Activity 1: Design Your Own Class!

### Task

- Create a class representing anything you like (e.g., Smartphone, Book, Superhero).
- Add attributes and methods to bring the class to life.
- Use constructors to initialize each object with unique values.
- Add an inheritance layer to explore **polymorphism** or **encapsulation**.

### Example (Superhero)

- **Base Class:** `Superhero` (name, power, city)
- **Child Classes:**
  - `FlyingHero` → adds flying ability
  - `TechHero` → adds gadgets
- **Methods:**
  - `introduce()` → introduces the hero
  - `use_power()` → redefined differently in each subclass

---

## Activity 2: Polymorphism Challenge!

### Task

- Create a program with **animals or vehicles** that share the same action (`move()`), but each defines it differently.

### Example (Vehicles)

- **Base Class:** `Vehicle`
- **Child Classes:**
  - `Car` → `move()` prints _"Driving 🚗"_
  - `Plane` → `move()` prints _"Flying ✈️"_
  - `Boat` → `move()` prints _"Sailing ⛵"_
  - `Bike` → `move()` prints _"Cycling 🚴"_

---

## How to Run

1. Clone/download this project.
2. Ensure **Python 3.x** is installed.
3. Run the files in terminal:

```bash
python superhero.py     # Activity 1
python vehicles.py      # Activity 2
```
