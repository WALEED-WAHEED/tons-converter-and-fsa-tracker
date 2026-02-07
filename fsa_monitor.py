"""
Flexible Spending Account (FSA) Monitor
Tracks FSA expenditures against the user's annual contribution
and reports whether spending is at, above, or below the contribution.
"""

# =============================================================================
# PSEUDOCODE
# =============================================================================
#
# 1. Prompt user to enter total FSA contribution for the year (whole number).
#    State in the prompt that maximum allowed contribution is $3,200.
# 2. Store the entered value in a variable (e.g., contribution).
# 3. Initialize running total of expenditures to 0.
# 4. Initialize count of expenditures to 0.
# 5. Start a while loop:
#    a. Prompt user to enter the amount of an FSA-approved expenditure (whole number).
#    b. If the entered amount is 0, exit the while loop.
#    c. Otherwise, add the amount to the running total of expenditures.
#    d. Increment the count of expenditures by 1.
#    e. Repeat from step 5a.
# 6. After the loop ends, print the total count of expenditures.
# 7. Print the total amount of FSA expenditures.
# 8. Compare total expenditures to contribution:
#    - If total expenditures equals contribution, print message "at" their contribution.
#    - If total expenditures is greater than contribution, print message "above" their contribution.
#    - If total expenditures is less than contribution, print message "below" their contribution.
# 9. End program.
#
# =============================================================================

# Prompt for total FSA contribution (whole number); max $3,200 stated in prompt
while True:
    try:
        contribution = int(input("Enter your total FSA contribution for the year (maximum allowed is $3,200): "))
        if contribution >= 0:
            break
    except ValueError:
        pass
    print("Please enter a single whole number.")

# Running total of expenditure amounts and count of expenditures
total_expenditures = 0
expenditure_count = 0

# While loop: prompt for each expenditure until user enters 0
while True:
    try:
        amount = int(input("Enter the amount of an FSA-approved expenditure (enter 0 to finish): "))
    except ValueError:
        print("Please enter one amount at a time (a single whole number).")
        continue
    if amount == 0:
        break
    if amount < 0:
        print("Please enter a non-negative amount.")
        continue
    total_expenditures += amount
    expenditure_count += 1

# Output: count, total expenditures, and status message
print(f"Total count of expenditures: {expenditure_count}")
print(f"Total amount of FSA expenditures: ${total_expenditures}")

if total_expenditures == contribution:
    print("Your total expenditures were at your total FSA contribution for the year.")
elif total_expenditures > contribution:
    print("Your total expenditures were above your total FSA contribution for the year.")
else:
    print("Your total expenditures were below your total FSA contribution for the year.")
