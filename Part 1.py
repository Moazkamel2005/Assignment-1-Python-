




def calculate_total(sales):
    return sum(sales)


def calculate_average(sales):
    return sum(sales) / len(sales)


def calculate_max(sales):
    return max(sales)


def calculate_min(sales):
    return min(sales)




sales = []
sales_dict = {}

day = 1

while True:
    try:
        sale = float(input(f"Enter sales for day {day}: "))

        if sale < 0:
            break

        sales.append(sale)
        sales_dict[day] = sale

        day += 1

    except ValueError:
        print("Invalid input! Please enter a number.")


# Display Results

print("\n--- Sales Report ---")

print("Sales List:", sales)
print("Sales Dictionary:", sales_dict)

if len(sales) > 0:

    total = calculate_total(sales)
    average = calculate_average(sales)
    maximum = calculate_max(sales)
    minimum = calculate_min(sales)

    print("Total Sales:", total)
    print("Average Sales:", average)
    print("Maximum Sale:", maximum)
    print("Minimum Sale:", minimum)

else:
    print("No sales data available.")
