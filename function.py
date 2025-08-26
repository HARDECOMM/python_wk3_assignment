# First Question

def calculate_discount(x, y):
    """
    Args:
        x (_price_): _the price_
        y (_discount_): _the discount_

    Returns:
        total or discount price based on condition 
    """
    if y >= 20:

        discount_amount = x * y/100
        return x - discount_amount
    else:
        return x


# Second Question

# Prompt the user for input
original_price = float(input("Enter the original price of the item: "))
discount_percentage = float(input("Enter the discount percentage: "))

# Calculate the final price
final_price = calculate_discount(original_price, discount_percentage)

# Print the result
if final_price < original_price:
    print(f"The final price after applying the discount is: ${final_price:.2f}")
else:
    print(f"No discount applied. The original price is: ${original_price:.2f}")