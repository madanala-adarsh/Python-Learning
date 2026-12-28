#Build a decision map

"""
Chosen Scenario: Online course access

Variables:

payment_completed (whether the enrollment fee or subscription is paid)

account_verified (whether the student's email/account is verified)

course_seats_available (whether the cohort still has open spots)

Decision Rules:

IF payment_completed AND account_verified AND course_seats_available > 0 THEN grant course access.

IF NOT account_verified THEN block access and prompt email verification.

IF account_verified AND NOT payment_completed THEN redirect to checkout.

IF payment_completed AND account_verified AND course_seats_available == 0 THEN place student on the waitlist.

------------------------------------------------------------------------------------------------------------------
Variable and value: course_seats_available = 0

Data type: int (integer)

Comparison operator: > (greater than)

Resulting Boolean condition: course_seats_available > 0 evaluates to False

How they work together
The variable holds the current state (0 open seats), and its int type tells Python that numeric comparisons are valid.
Applying > tests that state against the enrollment threshold (0), producing a Boolean (False).
An if statement then uses that True/False result to pick the branch—here, skipping immediate enrollment and routing the student to the waitlist instead.
"""

age = 17
has_permission = True

print("Checking access...")

if age >= 18:
    print("Adult access")

print("Check complete")

"""
1. Which lines will definitely execute?

Ans:age = age = 17, has_permission = True, print("Checking access..."),if age >= 18: check, and print("Check complete").

2. Which line depends on a condition?

Ans:print("Adult access").

3. What will the final output be when age = 17?

Ans:When age = 17, the condition 17 >= 18 is False, so print("Adult access") is skipped and the other two print calls run in order.

4. What changes when age = 20?

Ans:"Adult access" is printed between "Checking access..." and "Check complete"

"""