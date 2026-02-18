#Requirements (Magic Methods & Operator Overloading) - Task: Vector Math Library
"""
Create a Vector2D class with full operator support:

Attributes:
- x, y (coordinates)

Magic Methods to Implement:
- __init__(x, y)
- __str__() - returns "Vector(x, y)"
- __repr__() - returns "Vector2D(x, y)"
- __add__(other) - vector addition
- __sub__(other) - vector subtraction
- __mul__(scalar) - scalar multiplication
- __truediv__(scalar) - scalar division
- __eq__(other) - equality comparison
- __lt__(other) - less than (by magnitude)
- __len__() - returns magnitude (as int)
- __abs__() - returns magnitude (as float)
- __neg__() - returns negative vector
- __getitem__(index) - access x=0, y=1
- __setitem__(index, value) - set x or y by index

Regular Methods:
- magnitude() - returns length of vector
- normalize() - returns unit vector
- dot(other) - dot product
- distance_to(other) - distance to another vector
- angle_to(other) - angle between vectors (in degrees)
- rotate(degrees) - rotates the vector
- copy() - returns a new copy

Create at least 20 test cases covering all operations.
"""
#Test case
'''
# 1. Create vectors
v1 = Vector2D(3, 4)
v2 = Vector2D(1, 2)

# 2. String representation
print(v1)  # Vector(3, 4)
print(repr(v1))  # Vector2D(3, 4)

# 3. Addition
v3 = v1 + v2
print(v3)  # Vector(4, 6)

# 4. Subtraction
v4 = v1 - v2
print(v4)  # Vector(2, 2)

# 5. Scalar multiplication
v5 = v1 * 2
print(v5)  # Vector(6, 8)

# 6. Division
v6 = v1 / 2
print(v6)  # Vector(1.5, 2.0)

# 7. Equality
print(v1 == Vector2D(3, 4))  # True
print(v1 == v2)  # False

# 8. Comparison
print(v1 > v2)  # True (magnitude 5 > 2.236)

# 9. Length/Magnitude
print(len(v1))  # 5
print(abs(v1))  # 5.0

# 10. Negation
v7 = -v1
print(v7)  # Vector(-3, -4)

# 11. Indexing
print(v1[0])  # 3
print(v1[1])  # 4
v1[0] = 10
print(v1)  # Vector(10, 4)

# 12. Dot product
print(v1.dot(v2))

# 13. Distance
print(v1.distance_to(v2))

# 14. Normalization
v_unit = v1.normalize()
print(abs(v_unit))  # Should be 1.0

# 15. Rotation
v_rotated = v1.rotate(90)
'''
#Challenge
'''
Add Vector3D class with x, y, z
Add cross product for 3D vectors
Add matrix multiplication support
Create a Point class that uses vectors
Build a simple physics simulation using vectors
Add vector projection and reflection
'''
#Success Criteria
'''
All magic methods work correctly
Can use operators naturally (+, -, *, /, ==, <, etc.)
Understands __str__ vs __repr__
Proper type checking in operations
Immutability considerations (some methods return new objects)
'''

