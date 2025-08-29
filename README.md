# Week 5 Assignment: Object-Oriented Programming

## Activity 1: Design Your Own Class – Clothes

### Description
This program demonstrates object-oriented programming concepts using a `Clothes` class and a `DesignerClothes` subclass.  
It includes constructors, attributes, methods, inheritance, and method overriding. DesignerClothes inherits from Clothes and overrides the `display_info()` method to include the brand.

### Classes
- **Clothes**: Base class with attributes `cloth_type`, `size`, `color`, `price`.  
  - Method: `display_info()` prints the details of the clothing item.
- **DesignerClothes**: Subclass of Clothes with an additional attribute `brand`.  
  - Overrides `display_info()` to include brand information.

