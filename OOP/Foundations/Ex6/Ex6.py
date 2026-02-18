#Requirements (Composition - Objects Containing Objects) - Task: E-Commerce Shopping Cart
"""
Create a multi-class e-commerce system:

Class 1: Product
- Attributes: id, name, price, stock, category
- Method: reduce_stock(quantity)
- Method: restock(quantity)
- Method: apply_discount(percentage)

Class 2: CartItem
- Attributes: product (Product object), quantity
- Method: get_subtotal() - price × quantity
- Method: update_quantity(new_quantity)

Class 3: ShoppingCart
- Attributes: items (list of CartItem objects), customer_name
- Method: add_item(product, quantity)
- Method: remove_item(product_id)
- Method: update_item_quantity(product_id, new_quantity)
- Method: get_total() - sum of all subtotals
- Method: get_item_count() - total items (with quantities)
- Method: apply_coupon(code) - discounts based on code
- Method: checkout() - finalizes order, reduces stock
- Method: clear_cart()
- Method: get_receipt() - formatted receipt string

Class 4: Order (created after checkout)
- Attributes: order_id, cart (ShoppingCart), order_date, status
- Method: get_order_summary()
- Method: cancel_order() - returns items to stock

Test with at least 20 different products.
"""
#Test case
'''
# 1. Create products
laptop = Product(1, "Gaming Laptop", 1299.99, 10, "Electronics")
mouse = Product(2, "Wireless Mouse", 29.99, 50, "Electronics")
keyboard = Product(3, "Mechanical Keyboard", 89.99, 30, "Electronics")
# ... create 17 more products

# 2. Create shopping cart
cart = ShoppingCart("Alice")

# 3. Add items
cart.add_item(laptop, 1)
cart.add_item(mouse, 2)
cart.add_item(keyboard, 1)

# 4. Update quantities
cart.update_item_quantity(2, 3)  # Change mouse to 3

# 5. Calculate total
print(cart.get_total())

# 6. Apply coupon
cart.apply_coupon("SAVE10")  # 10% off

# 7. Get receipt
print(cart.get_receipt())

# 8. Checkout
order = cart.checkout()

# 9. Check stock updates
print(laptop.stock)  # Should be 9

# 10. Try to add out-of-stock item
laptop2 = Product(10, "Another Laptop", 999, 0, "Electronics")
cart.add_item(laptop2, 1)  # Should fail
'''
#Challenge
'''
Add shipping cost calculation (based on total weight)
Add tax calculation (based on location)
Implement "Save for Later" functionality
Add inventory low-stock warnings
Create a WishList class
Add product reviews and ratings
Implement bundle deals (buy 2 get 1 free)
'''
#Success Criteria
'''
ShoppingCart CONTAINS Product objects (composition)
Multiple objects working together
State changes propagate correctly (stock updates)
Complex calculations across objects
Understands object relationships
'''