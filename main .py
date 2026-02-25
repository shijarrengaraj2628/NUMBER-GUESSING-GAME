
print("🎯 Number Guessing Game")
print("Think of a number between 1 and 100")
input("Press Enter when ready")
low = 1
high = 100
for attempts in range(1, 8):
guess = (low + high) // 2
 print("Is your number", guess, "?")
    print("1. Too low")
    print("2. Too high")
  print("3. Correct")
    choice = input("Enter choice (1/2/3): ")
  if choice == "1":
        low = guess + 1
    elif choice == "2":
        high = guess - 1
    elif choice == "3":
        print("🎉 I guessed your number in", attempts, "attempts")
        break
    else:
        print("Invalid choice")
else:
    print("Game over")
