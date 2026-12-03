from modules import *



habitManager = HabitsManager()

#main loop
while True:
    choice = input("Vad vill du göra? [Show Habits: R] [New Habit: N] [Exit Program: X]: ")

    if choice.lower() == "r":
        habits = habitManager.get_habits()
        if not habits:
            print("\nYou have no habits. Get started by creating one!\n")
            continue
        habit_count = len(habits)

        i = 0
        for habit in habits:
            i += 1
            print(f"\n{i}: Habit Name: {habit.get_name()}, Times done: {habit.get_count()}")

        habit_choice = int(input("\nEnter Habit number you want to change/add count: "))
        selected_habit = habits[habit_choice-1]
        print(f"\n{habit_choice}: Habit Name: {selected_habit.get_name()}, Times done: {selected_habit.get_count()}")
        habit_action = input("[Change Habit: C] [Add Count by 1: P] [Add Custom Count: X] [Remove Habit: D] [Nothing: ENTER]: ")
        
        if habit_action.lower() == "c":
            new_habit_name = input("\nEnter New Habit Name: ")
            new_habit_count = int(input("Enter New Habit Count: "))
            selected_habit.set_name(new_habit_name)
            selected_habit.set_count(new_habit_count)

        elif habit_action.lower() == "p":

            selected_habit.add_count(1)
            print(f"\nCount updated by 1. Current count: {selected_habit.get_count()}")

        elif habit_action.lower() == "x":

            custom_count = int(input(f"\nEnter custom count. [Current Count: {selected_habit.get_count()}]"))
            selected_habit.set_count(custom_count)
            print(f"Count updated by {custom_count}. Current count: {selected_habit.get_count()}")
        
        elif habit_action.lower() == "d":
            habitManager.remove_habit(habit_choice)
            print(f"\nHabit '{selected_habit.get_name()}' ready for deletion!!")
            
    elif choice.lower() == "n": 
        new_habit_name = input("Enter new habit name: ")

        habitManager.create_new_habit(new_habit_name)

        print("Habit created!")

    elif choice.lower() == "x":
        exit()

    save_choice = input("\nSave Actions? [Y/N] ")
    if save_choice.lower() == "y":
        habitManager.save_habits()
    else:
        habitManager.load_habits()