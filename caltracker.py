print("Welcome to the Daily Calorie Tracker!")
print("---------------------------------------")

# Ask for user's daily calorie limit
daily_limit = float(input("Enter your daily calorie limit: "))

# Store meal data
meals = []
total_calories = 0

# Get user input for meals
while True:
    meal_name = input("\nEnter meal name (or type 'done' to finish): ").capitalize()
    if meal_name.lower() == "done":
        break
    calories = float(input(f"Enter calories for {meal_name}: "))
    meals.append((meal_name, calories))
    total_calories += calories

# Display summary
print("\nHere are the meals you entered:")
for meal, cal in meals:
    print(f"{meal} - {cal} calories")

# Calculate stats
if len(meals) > 0:
    avg_calories = total_calories / len(meals)
else:
    avg_calories = 0

print(f"\nTotal calories consumed today: {total_calories}")
print(f"Average calories per meal: {avg_calories:.2f}")

# Check if user is within limit
if total_calories <= daily_limit:
    print("✅ You are within your daily calorie limit. Great job!")
else:
    print("⚠ You exceeded your daily calorie limit. Try to balance it tomorrow.")