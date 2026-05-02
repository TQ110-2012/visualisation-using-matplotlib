import matplotlib.pyplot as plt

# Sample Data
months = ['Jan', 'Feb', 'Mar', 'Apr', 'May']
sales = [2500, 3200, 2800, 4100, 3900]
expenses = [2000, 2100, 1900, 2500, 2300]

# 1. Line Plot (Great for showing trends over time)
plt.figure(figsize=(8, 4))
plt.plot(months, sales, marker='o', color='blue', label='Sales')
plt.plot(months, expenses, marker='s', linestyle='--', color='red', label='Expenses')

# Adding Titles and Labels
plt.title("Monthly Performance")
plt.xlabel("Month")
plt.ylabel("Amount ($)")
plt.legend()  # Shows the labels for Sales and Expenses
plt.grid(True)
plt.show()

# 2. Bar Chart (Best for comparing categories)
plt.bar(months, sales, color='skyblue')
plt.title("Sales by Month")
plt.show()

# 3. Pie Chart (Perfect for showing parts of a whole)
categories = ['Rent', 'Staff', 'Utilities', 'Supplies']
costs = [1200, 2500, 400, 900]
plt.pie(costs, labels=categories, autopct='%1.1f%%', startangle=140)
plt.title("Expense Breakdown")
plt.show()
