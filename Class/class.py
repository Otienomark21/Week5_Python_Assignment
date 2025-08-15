#
# Assignment 1: Design Your Own Class! 🏗️
#
# This code creates a base class 'Book' and a subclass 'Ebook' to demonstrate
# key OOP concepts like constructors, attributes, methods, inheritance,
# polymorphism, and encapsulation.
#

# The base class for a Book
class Book:
    """A class to represent a physical book."""

    # The constructor method (__init__). It runs when a new Book object is created.
    
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self._price = price  # Encapsulated price attribute

    # A method to display the book's details
    def get_details(self):
        """Returns a formatted string with the book's title and author."""
        return f"Title: '{self.title}', Author: {self.author}"

    # A method to access the protected price attribute (Encapsulation in action)
    def get_price(self):
        """Returns the price of the book."""
        return self._price

# The subclass 'Ebook' inherits from the 'Book' class..
class Ebook(Book):
    """A class to represent an electronic book, inheriting from Book."""

    # The constructor for the Ebook.
    # It calls the parent's constructor using super() to initialize
    # the inherited attributes (title, author, price).
    # It also adds its own unique attribute: file_size.
    def __init__(self, title, author, price, file_size):
        super().__init__(title, author, price)
        self.file_size = file_size

    # This method OVERRIDES the get_details() method from the parent class.
    # This is a key example of POLYMORPHISM. The same method name behaves
    # differently based on the class it belongs to.
    def get_details(self):
        """
        Returns a formatted string with all Ebook details,
        including the file size.
        """
        # Call the parent's get_details() to reuse its code
        parent_details = super().get_details()
        return f"{parent_details}, File Size: {self.file_size} MB"


# --- Demonstration of the Classes ---

# 1. Create a new object (instance) of the Book class
physical_book = Book("The Hitchhiker's Guide to the Galaxy", "Douglas Adams", 12.99)
print("--- Physical Book Object ---")
print(physical_book.get_details())
print(f"Price: ${physical_book.get_price():.2f}")
print("-" * 30)

# 2. Create a new object of the Ebook subclass
digital_book = Ebook("Neuromancer", "William Gibson", 9.99, 2.5)
print("--- Ebook Object (Inherits from Book) ---")
print(digital_book.get_details()) # This calls the OVERRIDDEN method
print(f"Price: ${digital_book.get_price():.2f}")
print("-" * 30)


