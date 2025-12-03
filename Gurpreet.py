# ------------------------------------------------------------
#      LIST STATISTICS CALCULATOR  (BEGINNER FRIENDLY)
# ------------------------------------------------------------

# This program calculates:
# Sum, Mean, Median, Mode, Minimum, Maximum, Range
# from a list of numbers entered by the user.
# It uses simple Python concepts—loops, lists, sorting, dicts.


# ------------------------------------------------------------
# Function: Calculate Sum
# ------------------------------------------------------------
def calculate_sum(numbers):
    total = 0
    for num in numbers:
        total += num
    return total


# ------------------------------------------------------------
# Function: Calculate Mean (Average)
# ------------------------------------------------------------
def calculate_mean(numbers):
    total = calculate_sum(numbers)
    count = len(numbers)
    return total / count


# ------------------------------------------------------------
# Function: Calculate Median
# ------------------------------------------------------------
def calculate_median(numbers):
    sorted_list = sorted(numbers)
    n = len(sorted_list)

    if n % 2 != 0:  # Odd count
        return sorted_list[n // 2]
    else:  # Even count → average of two middle numbers
        mid1 = sorted_list[n // 2 - 1]
        mid2 = sorted_list[n // 2]
        return (mid1 + mid2) / 2


# ------------------------------------------------------------
# Function: Calculate Mode (Most Frequent)
# ------------------------------------------------------------
def calculate_mode(numbers):
    frequency = {}

    # Make frequency dictionary
    for num in numbers:
        if num in frequency:
            frequency[num] += 1
        else:
            frequency[num] = 1

    # Find highest frequency
    max_count = max(frequency.values())
    modes = []

    for num, count in frequency.items():
        if count == max_count:
            modes.append(num)

    if len(modes) == len(numbers):
        return "No mode"
    return modes


# ------------------------------------------------------------
# Additional Beginner Stats
# ------------------------------------------------------------
def calculate_min(numbers):
    lowest = numbers[0]
    for num in numbers:
        if num < lowest:
            lowest = num
    return lowest


def calculate_max(numbers):
    highest = numbers[0]
    for num in numbers:
        if num > highest:
            highest = num
    return highest


def calculate_range(numbers):
    return calculate_max(numbers) - calculate_min(numbers)


# ------------------------------------------------------------
# Function: Get List Input from User
# ------------------------------------------------------------
def get_user_numbers():
    while True:
        user_input = input("Enter numbers separated by commas: ")

        try:
            numbers = [float(x.strip()) for x in user_input.split(",")]
            return numbers
        except:
            print("❌ Invalid input! Please enter only numbers separated by commas.\n")


# ------------------------------------------------------------
# MAIN PROGRAM LOOP
# ------------------------------------------------------------

print("====================================================")
print("              LIST STATISTICS CALCULATOR           ")
print("====================================================\n")

while True:
    print("📌 Please enter your list of numbers.")
    numbers = get_user_numbers()

    print("\n📊 Calculating statistics...\n")

    # Perform all calculations
    total_sum = calculate_sum(numbers)
    mean = calculate_mean(numbers)
    median = calculate_median(numbers)
    mode = calculate_mode(numbers)
    minimum = calculate_min(numbers)
    maximum = calculate_max(numbers)
    range_value = calculate_range(numbers)

    # Display results
    print("----------------------------------------------------")
    print("                    RESULTS                         ")
    print("----------------------------------------------------")
    print("Numbers Entered :", numbers)
    print("Sum             :", total_sum)
    print("Mean (Average)  :", mean)
    print("Median          :", median)
    print("Mode            :", mode)
    print("Minimum         :", minimum)
    print("Maximum         :", maximum)
    print("Range           :", range_value)
    print("----------------------------------------------------\n")

    # Ask user if they want to continue
    again = input("Do you want to analyze another list? (yes/no): ").lower()

    if again != "yes":
        print("\nThank you for using the List Statistics Calculator! 😊")
        break

    print("\n-------------------------------------------\n")
      
