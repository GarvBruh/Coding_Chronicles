def total_attributes(strength, intelligence, stamina):
    return strength + intelligence + stamina

def average_attributes(total):
    return total / 3

def rank(average):
    if average >= 90:
        return "Legend"
    elif average >= 75:
        return "Elite"
    elif average >= 60:
        return "Advanced"
    elif average >= 40:
        return "Intermediate"
    else:
        return "Novice"
    
def title(strength, intelligence, stamina):
    if strength > intelligence:
        return "Sword Specialist"
    elif intelligence > strength:
        return "Arcane Scholar"
    else:
        return "Balanced Adventurer"
    
name = input("Enter your name: ")
age = int(input("Enter your age: "))

strength = int(input("Enter your Strength stat: "))
intelligence = int(input("Enter your Intelligence stat: "))
stamina = int(input("Enter your Stamina stat: "))

total = total_attributes(strength, intelligence, stamina)
average = average_attributes(total)
    
if age < 16:
    print(f"Sorry {name}, you must be at least 16 years old to register as an adventurer.")
else:
    print("\n===== Adventurer Registration Complete =====")
    print(f"\nWelcome {name}! \nYour adventurer rank is: {rank(average)}")
    print(f"Your title is: {title(strength, intelligence, stamina)}")
    print(f"Your average attribute score is: {average:.2f}")
    print(f"Total attribute score: {total}")
    print(f"Strength: {strength}, Intelligence: {intelligence}, Stamina: {stamina}")
    print("Thank you for registering as an adventurer! Prepare for your journey ahead.")
    print("Remember to train hard and stay vigilant. Good luck!")
