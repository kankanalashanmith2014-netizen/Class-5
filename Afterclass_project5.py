homework_time = int(input("Enter today's homework time in minutes:  "))
if homework_time > 45:
   
    print("That is a long homework session")
    print("\n")
    print("Also remember to take breaks!")
    print("\n")
    

free_time = input("Is there free time after homework? (Yes/No)")

print("Reminder:pick a hobby for your free time")
print("\n")
print("^"*6,"DAILY PLAN","^"*6)
print("Homework time:",homework_time)
print("Plan:Start homework now")
print("Free time after homework:",free_time)