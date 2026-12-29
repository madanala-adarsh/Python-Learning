# Basic if

age = 20

if age >= 18:
    print("Adult user")
    print("Access granted to adult features.")

# if-else

temperature = 25

if temperature > 30:
    print("It's hot!")
else:
    print("Nice weather!")


# Ordered if-elif-else grade engine
score = 75

if score >= 90:
    print("A - Excellent!")
elif score >= 80:
    print("B - Good job!")
elif score >= 70:
    print("C - Keep it up!")
else:
    print("F - Need improvement")

# Python evaluates an if-elif-else chain from top to bottom and stops at the first
# matching condition, so putting score >= 80 first would catch scores of 90 or
# higher and never let them reach A - Excellent!.

# Multiple conditions

age = 25
has_license = True
weekend = False
holiday = True
raining = False

if age >= 18 and has_license:
    print("TRUE: person can drive")
else:
    print("FALSE: person cannot drive")

if weekend or holiday:
    print("TRUE: it's a day off")
else:
    print("FALSE: it's not a day off")

if not raining:
    print("TRUE: it is suitable to go outside")
else:
    print("FALSE: it is not suitable to go outside")


# Nested decision

has_ticket = False
age = 20

if has_ticket:
    if age >= 18:
        print("Enjoy the movie!")
    else:
        print("Need adult supervision")
else:
    print("Buy a ticket first")

    # Debug three common mistakes

    # Missing colon
    """

    if x > 5
        print("Big")

    Here the colon is missing as python searches for colon during if execution it fails during compilatiion.
    """
    x = 6
    if x > 5:
        print("Big")

    # Assignment instead of comparison

    """
    if x = 5:
    print("Five")
    
    Here the '=' symbol denotes values is assigned to the x variabble but not matvhinf the value.
    """
    if x == 5:
        print("Five")

    # Wrong indentation

    """
    if True:
    print("Hello")
    
    Here the indetation spacing is wrong,in pyhton indedation is very important
    """
    if True:
        print("Hello")
