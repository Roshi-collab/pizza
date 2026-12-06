# Pseudocode

# Start the program

# Ask the customer which pizza size they want
# Ask the customer how many toppings they want
# Ask for the delivery distance in miles

# If the pizza size is small, the cost is $8
# Else if the pizza size is large, the cost is $12

# Calculate the toppings cost by multiplying the number of toppings by $1

# If the delivery distance is 0, there is no delivery fee
# Else if the distance is less than or equal to 5 miles, charge $2
# Else subtract 5 from the distance and charge $1 for each extra mile
# Add the extra delivery charge to the initial $2

# Add the pizza cost, toppings cost and delivery cost

# Display the total cost using an f-string

# End the program



# Ask the customer for the order details
pizza_size = input("Which pizza size would you like? (small/large): ")
pizza_toppings = int(input("How many toppings do you want? "))
distance_miles = float(input("How many miles away? "))


# calculate the pizza cost based on the size
if pizza_size == "small":
    pizza_cost = 8
elif pizza_size == "large":
    pizza_cost = 12


# Calculate the toppings cost
toppings_cost = pizza_toppings * 1


# calculate the delivery cost
if distance_miles <= 5:
    delivery_cost = 2
elif distance_miles > 5:
    delivery_cost = 2 + (distance_miles - 5) * 1


# calculate the total cost
total_cost = pizza_cost + toppings_cost + delivery_cost


# display the total cost using an f-string
print(f"The total cost of your pizza order is: ${total_cost:.2f}")