#Turn real situations into program decisions

#ATM access

password = input("Enter you pass to access ATM:")

if password=="Super":
        print("Access Granted")
else:
        print("Access not granted:Password is wrong")

#Weather app

temperature = float(input("Enter temperature in C: "))

if temperature < 0:
    print("Snow warning: Temperature is below 0.")
else:
    print("No snow warning.")

#Game

health = int(input("Enter player health: "))

if health <= 0:
    print("Game Over")
else:
    print("Keep playing")

#MobileApp

button_clicked = input("Did the user click the button? (yes/no): ").strip().lower()

if button_clicked == "yes":
    print("Action performed")
else:
    print("No action taken")
   