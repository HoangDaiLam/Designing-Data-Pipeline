#Requirements (Multiple Objects Interacting) - Task: Create a Library Management System
"""
Create TWO classes:

Class 1: Book
- Attributes: title, author, isbn, is_available (default True)
- Method: borrow() - marks as unavailable
- Method: return_book() - marks as available

Class 2: Library
- Attributes: name, books (list of Book objects)
- Method: add_book(book) - adds a book
- Method: remove_book(isbn) - removes a book
- Method: find_book(title) - searches for book
- Method: borrow_book(isbn) - borrows a book if available
- Method: return_book(isbn) - returns a borrowed book
- Method: list_available_books() - shows all available books
- Method: list_all_books() - shows all books with status

Test with at least 10 books.
"""
#Test case
'''
# 1. Create library and books
library = Library("City Library")
book1 = Book("Python Crash Course", "Eric Matthes", "978-1593276034")
book2 = Book("Clean Code", "Robert Martin", "978-0132350884")
# ... add 8 more books

# 2. Add books to library
library.add_book(book1)
library.add_book(book2)

# 3. List all books
library.list_all_books()

# 4. Borrow a book
library.borrow_book("978-1593276034")
print(book1.is_available)  # Should be False

# 5. Try to borrow same book again (should fail)
library.borrow_book("978-1593276034")

# 6. Return book
library.return_book("978-1593276034")

# 7. Search for book
found = library.find_book("Clean Code")
'''
#Challenge
'''
What if you add the same book twice (same ISBN)?
What if you try to return a book that wasn't borrowed?
Add a due date system (books borrowed for 14 days)
Add late fees calculation
'''
#Success Criteria
'''
Two classes working together
Library contains multiple Book objects
Objects maintain their own state
Can search and filter objects
'''