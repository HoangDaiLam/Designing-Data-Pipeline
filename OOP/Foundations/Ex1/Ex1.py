#Requirements (Basic Class Structure) - Task: Create a Book Class
"""
Create a Book class with:
- Attributes: title, author, pages, price
- Method: display_info() - prints book details
- Method: apply_discount(percentage) - reduces price
- Method: is_long() - returns True if pages > 300

Create 5 different books and test all methods.
"""
#Test case
'''
# 1. Create a book
book1 = Book("1984", "George Orwell", 328, 15.99)

# 2. Display info
book1.display_info()
# Output: "1984" by George Orwell, 328 pages, $15.99

# 3. Apply discount
book1.apply_discount(10)  # 10% off
print(book1.price)  # Should be 14.39

# 4. Check if long
print(book1.is_long())  # Should be True

# 5. Create multiple books and compare
'''
#Challenge
'''
What happens if price is negative?
What if pages is a string?
Can you apply a 150% discount?
Add validation to prevent these issues
'''
#Success Criteria
'''
Can create book objects
All methods work correctly
Handles edge cases with validation
Can explain what self does
'''