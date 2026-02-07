"""
US Tons to Imperial Tons Conversion Table
Uses a for loop with range() to display a table of US (short) tons
and equivalent imperial (long) tons. User specifies start, stop, and step.
"""

# =============================================================================
# PSEUDOCODE
# =============================================================================
#
# 1. Store the US tons to imperial tons conversion factor in a named constant
#    (at least 9 significant digits).
# 2. Prompt user for start value for US tons. Validate using a loop with walrus
#    operator until a positive whole number is entered. Store in start.
# 3. Prompt user for stop value for US tons. Validate using a loop with walrus
#    operator until a positive whole number is entered. Store in stop.
# 4. Prompt user for step value for US tons. Validate using a loop with walrus
#    operator until a positive whole number is entered. Store in step.
# 5. Print column heading "US Tons" centered in a column 10 characters wide.
# 6. Print column heading "Imperial Tons" right-aligned in a column 13 characters wide.
# 7. Print a separator line.
# 8. For each value us_tons in range(start, stop, step):
#    a. Calculate imperial_tons = us_tons times the conversion factor.
#    b. Print us_tons centered in 10 characters and imperial_tons with 3 decimal
#       places right-aligned in 13 characters.
# 9. End program.
#
# =============================================================================

# Conversion factor: 1 US short ton = 2000 lb, 1 imperial long ton = 2240 lb
# 2000/2240 = 0.892857142857... (at least 9 significant digits)
US_TONS_TO_IMPERIAL_TONS = 0.8928571428571429

# Prompt and validate start (positive whole number) using walrus operator
while (start_str := input("Enter the start value for US tons: ")).strip() == "" or not start_str.isdigit() or (start := int(start_str)) <= 0:
    print("Please enter a positive whole number.")

# Prompt and validate stop (positive whole number) using walrus operator
while (stop_str := input("Enter the stop value for US tons: ")).strip() == "" or not stop_str.isdigit() or (stop := int(stop_str)) <= 0:
    print("Please enter a positive whole number.")

# Prompt and validate step (positive whole number) using walrus operator
while (step_str := input("Enter the step value for US tons: ")).strip() == "" or not step_str.isdigit() or (step := int(step_str)) <= 0:
    print("Please enter a positive whole number.")

# Column headings with same widths and alignments as data
print(f"{'US Tons':^10}{'Imperial Tons':>13}")
print("-" * 23)

# Display table using for loop with range
for us_tons in range(start, stop, step):
    imperial_tons = us_tons * US_TONS_TO_IMPERIAL_TONS
    print(f"{us_tons:^10}{imperial_tons:>13.3f}")
