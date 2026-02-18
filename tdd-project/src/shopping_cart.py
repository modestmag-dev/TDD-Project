"""
Shopping Cart - YOUR TDD IMPLEMENTATION

Instructions:
1. Open tests/test_shopping_cart.py
2. Read Exercise 1
3. Run the test (it will fail - RED)
4. Come back here and write code to make it pass (GREEN)
5. Refactor if needed
6. Move to the next exercise

Remember: Only write enough code to pass the current failing test!
"""

from src.product import Product


class ShoppingCart:
    """
    A shopping cart that holds products and calculates totals.
    
    You will implement this class using TDD.
    Start with the tests in tests/test_shopping_cart.py
    """
    
    def __init__(self):
        """Initialize an empty shopping cart."""
        # TODO: Exercise 1 - Initialize the cart 
        self.items = {} # Empty dictionary initialized to hold the items for the cart.
        self.total_cost = 0.0 # Initialized price value for the total amount for the shopping kart items.
        self.current_discount = 0 # Initialized discount value for the shopping cart.
        self.bulk_group_quantity = 0 # Initialized quantity value for the total number of items set up for a bulk discount.
        self.buying_size = 0 # Initialized quantity value for the number of items that must be bought to receive a bulk discount.
        self.free_size = 0 # Initialized quantity value for the number of free items received from a bulk discount.
        self.remaining_quantity = 0 # Initialized quantity for the number of items where the bulk discount can still be applied.
    
    # TODO: Add methods as required by the tests
    def is_empty(self):
        """Indicates if shopping cart is empty or not."""
        return not self.items # Returns True if the items dictionary is empty, otherwise returns False.

    def item_count(self):
        """Returns the total number of items in the cart."""
        return sum(self.items.values()) # Returns the total number of items in the shopping cart.
    
    def total(self):
        """Returns the total cost of all items in the cart."""
        return self.total_cost # Returns the total cost of all items in the shopping cart.
    
    def add(self, product: Product, quantity=1):
        """Adds a product to the cart (displaying item name alongside quantity as key-definition pairing)."""
        if product.name in self.items:
            self.items[product.name] += quantity # Increments count if the product is already in the cart.
        else:
            self.items[product.name] = quantity # Adds the product (with proper quantity) to cart if it is not there already.

        # Checks if there are group sizes set for a bulk discount to see if one is set up before running.        
        if self.buying_size > 0 and self.free_size > 0:
            
            # Initializes a counter that increases every time a group of items has had a bulk discount applied to it.
            products_selected = self.bulk_group_quantity

            # Sets the remaining quantity to the overall quantity minus the item amount from one bulk discount sale.
            self.remaining_quantity = quantity - self.bulk_group_quantity
            
            # While the products handled is less than the quanitiy of a single item, repeat process.
            while(products_selected < quantity and self.remaining_quantity >= self.bulk_group_quantity):
                self.set_bulk_discount(product, self.buying_size, self.free_size) # Self calls for the bulk discount method.
                products_selected += self.bulk_group_quantity # Increments the products selected by the total group size.
                self.remaining_quantity -= self.bulk_group_quantity # Decreases the remaining quantity by the group size.

        # Resets the buying and free sizes back to 0 after every bulk discount application to prevent items not intended
        # for the discount to recieve it.
        self.buying_size = 0
        self.free_size = 0
            
        self.total_cost += product.price * quantity # Adds the total cost by the price of the product multiplied by quantity.
        self.total_cost = round(self.total_cost, 2) # Rounds the total cost to 2 decimal spots (cents), just like real money.

    def contains(self, product: Product):
        """Checks if the cart contains a specific item."""
        return product.name in self.items # Returns True if the product is in the cart, otherwise returns False.
    
    def get_quantity(self, product: Product):
        """Returns the quantity of a specified product in the cart."""
        return self.items.get(product.name, 0) # Returns the product quantity if it is in the cart, returns 0 otherwise.
    
    def remove(self, product: Product, quantity=1):
        """Removes a product from the cart (decreasing quantity or removing it entirely)."""
        if product.name not in self.items:
             raise ValueError(f"{product.name} not in cart") # Raises a ValueError if the product is not in the cart.
        
        self.items[product.name] -= quantity # Subtracts the quantity of the product by the specified quantity.

        if self.items[product.name] <= 0: # If quantity of the product is less than or equal to 0, it is removed from the cart.
            del self.items[product.name]
    
        self.total_cost -= product.price * quantity # Decreases the total cost by the price of the product times the quantity.

    def clear(self):
        """Empties the cart of all items."""
        self.items.clear() # Clears all items from the cart.
        self.total_cost = 0.0 # Resets the total cost to 0.0.

    def apply_discount(self, percentage):
        """Applies a percentage discount to the total cost."""
        if percentage < 0:
            # Raises ValueError if the discount percentage is less than 0.
            raise ValueError("Discount value too small, percentage must be between 0 and 100")
        
        elif percentage > 100:
            # Raises ValueError if the discount percentage is greater than 100.
            raise ValueError("Discount value too large, percentage must be between 0 and 100")
        
        if hasattr(self, 'current_discount') and self.current_discount > 0:
            # Removes the previous discount from the total cost if there is one already applied.
            self.total_cost /= (1 - self.current_discount / 100)

        self.total_cost *= (1 - percentage / 100) # Applies the percentage discount to the cart total cost.
        self.total_cost = round(self.total_cost, 2) # Rounds the total cost with the discount to 2 decimal spots (cents).

        self.current_discount = percentage # Updates the current discount so it equals the new percentage.

    def remove_discount(self):
        """Removes any applied discount from the total cost."""
        if hasattr(self, 'current_discount') and self.current_discount > 0:
            self.total_cost /= (1 - self.current_discount / 100) # Removes the current discount from the total cost.
            self.total_cost = round(self.total_cost, 2) # Rounds the total cost after removing the discount to 2 decimal spots.
            self.current_discount = 0 # Resets the current discount to 0 due to its removal.

    def set_bulk_discount(self, product: Product, buy_quantity=0, free_quantity=0):
        """Sets a bulk discount for a specific product (such as buy 2 get 1 free)."""
        if buy_quantity <= 0 or free_quantity < 0:
            # Raises ValueError if the buy quantity is less than or equal to 0, or if the free quantity is negative.
            raise ValueError("Invalid bulk discount parameters/out of range.")

        self.buying_size = buy_quantity # Sets the buying size for the bulk discount.
        self.free_size = free_quantity # Sets the free size for the bulk discount.        
        
        # Gets the total quantity of the buying and free items for the bulk discount.
        self.bulk_group_quantity = buy_quantity + free_quantity 
        
        self.total_cost -= free_quantity * product.price # Decreases the total cost by the price of the free item in advance.
        self.total_cost = round(self.total_cost, 2) # Rounds the total cost after applying bulk discount to 2 decimal spots.

    # Remember: Only add a method when a test requires it!
