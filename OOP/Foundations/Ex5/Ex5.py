#Requirements (Encapsulation & Properties) - Task: Secure User Account System
"""
Create a User class with PROPER encapsulation:

Private Attributes (use __ prefix):
- __password (hashed, never readable)
- __email
- __login_attempts (tracks failed logins)

Public Attributes:
- username
- created_at (timestamp)
- is_active

Properties (use @property decorator):
- email (can read, can set with validation)
- account_age (read-only, calculated from created_at)
- is_locked (read-only, True if login_attempts >= 3)

Methods:
- set_password(new_password) - validates and hashes password
- check_password(password) - validates login attempt
- reset_login_attempts() - admin function
- deactivate_account() - marks account inactive
- send_email(subject, message) - simulates email

Validation Rules:
- Email must contain @ and .
- Password must be at least 8 characters
- Username must be 3-20 characters, alphanumeric only
"""
#Test case
'''
# 1. Create user with validation
user1 = User("alice123", "alice@example.com", "SecurePass123")

# 2. Try to access private attributes (should fail)
# print(user1.__password)  # AttributeError

# 3. Use properties properly
print(user1.email)  # Can read
user1.email = "newemail@example.com"  # Can set with validation
user1.email = "invalid"  # Should fail validation

# 4. Check read-only properties
print(user1.account_age)  # Can read
# user1.account_age = 100  # Should not be possible

# 5. Test password system
user1.check_password("WrongPass")  # Fail 1
user1.check_password("WrongPass")  # Fail 2
user1.check_password("WrongPass")  # Fail 3
print(user1.is_locked)  # Should be True

# 6. Try to login when locked (should fail)
user1.check_password("SecurePass123")  # Should not work even if correct
'''
#Challenge
'''
Implement actual password hashing (use hashlib)
Add password strength meter
Add email verification system
Add two-factor authentication
Create a UserManager class to handle multiple users
'''
#Success Criteria
'''
Proper use of private attributes (__)
Understands @property decorator
Can create read-only properties
Proper validation in setters
Encapsulation prevents direct access
'''