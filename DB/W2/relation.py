#Requirement
'''
Design and implement two tables and link them together. Create inserts into the table. Create also a 
SELECT -query. 
1. Books and authors 
2. Departments and employees 
3. Customers and orders 
4. Consultant and meetings 
5. Directors and movies
'''
#Why are these two tables? What is the context ?
'''
A customer can place many orders
An order contain all of the small orders blongs to one customer only
This is what we call "One to many relationship"
'''
#How do we represent that in a database?
'''
The customers table gets a primary key (customer_id)
The orders table gets a foreign key referencing that priimary key
This is the foundation of relational database design.
'''
