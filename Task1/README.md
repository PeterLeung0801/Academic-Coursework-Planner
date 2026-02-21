# Task 1 – Academic Coursework Planner System

## Description

This system is designed to assist university students in managing academic coursework, including assignments, projects, and study tasks.

The system supports deadline tracking and priority classification to enhance academic planning efficiency.

---

## Core Functionalities

1. Add coursework item
2. Add priority coursework item
3. Mark coursework as completed
4. Delete coursework
5. Display coursework sorted by deadline
6. Save and load data automatically

---

## OOP Design

### Encapsulation
Private attributes are defined in the Task class:
- __tid
- __name
- __deadline
- __completed

Access is controlled through getter methods.

### Inheritance
PriorityTask extends Task by adding priority classification.

### Polymorphism
The display() method is overridden in PriorityTask.

### Composition
CourseworkManager manages multiple Coursework objects.

### Modular Programming
The system is divided into:
- models/
- core/
- main.py
- gui.py

---

## Data Persistence

All coursework data are stored in JSON format and automatically loaded upon system startup.