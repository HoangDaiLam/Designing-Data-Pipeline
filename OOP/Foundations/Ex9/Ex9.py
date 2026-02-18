#Requirements (Complex System - Multiple Classes Interacting) - Task: Restaurant Management System
"""
Create a complete restaurant system with multiple interacting classes:

Class 1: MenuItem
- Attributes: id, name, price, category, ingredients, prep_time
- Method: update_price(new_price)

Class 2: Order
- Attributes: order_id, items (list of MenuItem), status, timestamp
- Method: add_item(item)
- Method: remove_item(item_id)
- Method: calculate_total()
- Method: apply_discount(percentage)
- Method: update_status(new_status)

Class 3: Table
- Attributes: table_number, capacity, is_occupied, current_order
- Method: seat_customers(num_customers)
- Method: take_order(order)
- Method: get_bill()
- Method: clear_table()

Class 4: Staff (Base Class)
- Attributes: employee_id, name, shift, hourly_wage
- Method: clock_in()
- Method: clock_out()
- Method: calculate_pay(hours)

Class 5: Waiter (inherits Staff)
- Additional: assigned_tables, tips_earned
- Method: serve_table(table)
- Method: take_order_from_table(table, order)
- Method: deliver_food(table)
- Method: receive_tip(amount)

Class 6: Chef (inherits Staff)
- Additional: specialty, orders_cooking
- Method: receive_order(order)
- Method: cook_order(order)
- Method: complete_order(order)

Class 7: Manager (inherits Staff)
- Additional: managed_staff
- Method: hire_staff(staff)
- Method: fire_staff(staff_id)
- Method: generate_daily_report()
- Method: handle_complaint(complaint)

Class 8: Restaurant
- Attributes: name, menu, tables, staff, orders, revenue
- Method: open_restaurant()
- Method: close_restaurant()
- Method: add_menu_item(item)
- Method: remove_menu_item(item_id)
- Method: process_new_customer(num_customers)
- Method: process_order(table_number, order)
- Method: complete_order(order_id)
- Method: calculate_daily_revenue()
- Method: get_best_selling_items()
- Method: get_average_order_value()

Simulation Requirements:
- Create a restaurant with 10 tables
- Create a menu with 30+ items (appetizers, mains, desserts, drinks)
- Hire 3 waiters, 2 chefs, 1 manager
- Simulate a full day:
  - 50 customers come in (groups of 1-6)
  - Orders are taken, cooked, served
  - Bills are paid, tips given
  - Generate end-of-day report
"""
#Test case
'''
# 1. Setup restaurant
restaurant = Restaurant("The Pythonic Table")

# 2. Create menu
restaurant.add_menu_item(MenuItem(1, "Caesar Salad", 12.99, "Appetizer", ["lettuce", "chicken"], 10))
restaurant.add_menu_item(MenuItem(2, "Steak", 29.99, "Main", ["beef", "potatoes"], 25))
# ... add 28 more items

# 3. Setup tables
for i in range(1, 11):
    restaurant.tables.append(Table(i, capacity=random.randint(2, 6)))

# 4. Hire staff
waiter1 = Waiter("W001", "Alice", "Morning", 15)
waiter2 = Waiter("W002", "Bob", "Evening", 15)
chef1 = Chef("C001", "Gordon", "All Day", 25, "Italian")
manager = Manager("M001", "Karen", "All Day", 30)

restaurant.hire_staff(waiter1)
# ... hire others

# 5. Simulate customer arrival
restaurant.process_new_customer(4)  # Group of 4

# 6. Waiter takes order
table1 = restaurant.tables[0]
order = Order()
order.add_item(restaurant.menu[0])  # Caesar Salad
order.add_item(restaurant.menu[1])  # Steak
waiter1.take_order_from_table(table1, order)

# 7. Chef cooks
chef1.receive_order(order)
chef1.cook_order(order)
chef1.complete_order(order)

# 8. Deliver and pay
waiter1.deliver_food(table1)
bill = table1.get_bill()
waiter1.receive_tip(bill * 0.15)  # 15% tip
table1.clear_table()

# 9. End of day report
report = manager.generate_daily_report()
print(report)
'''
#Challenge
'''
Add reservation system
Add ingredient inventory tracking
Add online ordering
Add delivery system with drivers
Add kitchen display system (order queue)
Add rating/review system
Add loyalty program
Add dynamic pricing (happy hour)
Add special events handling
Create visualization of table occupancy
'''
#Success Criteria
'''
8+ classes working together
Proper inheritance (Staff → Waiter/Chef/Manager)
Complex state management
Full simulation works end-to-end
Realistic business logic
Data flows correctly between classes
'''

