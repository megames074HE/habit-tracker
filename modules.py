import os
import json

class Habits:
    def __init__(self, name, count=0):
        self._name = name
        self._count = count

    def get_name(self):
        return self._name

    def set_name(self, new_name):
        if new_name:
            self._name = new_name

    def get_count(self):
        return self._count

    def set_count(self, new_count):
        if new_count:
            self._count = new_count

    def add_count(self, add_count):
        if add_count:
            self._count += add_count

    def return_habit_dict(self):
        return {
            "name": self._name,
            "count": self._count
        }

class HabitsManager:

    def __init__(self, filename="habits.json"):
        self._json_file = filename
        self._habits = []
        self.load_habits()

    def create_new_habit(self, name, count=0):
        self._created_habit = Habits(name, count)
        self.new_habit(self._created_habit)

    def remove_habit(self, index):
        self._habits.pop(index-1)

    def new_habit(self, habit):
        self._habits.append(habit)
        

    def get_habits(self): 
        return self._habits

    def save_habits(self):
        with open(self._json_file, "w", encoding="utf-8") as file:
            data = [habit.return_habit_dict() for habit in self._habits]
            json.dump(data, file, indent=4, ensure_ascii=False)

    def load_habits(self):
        if not os.path.exists(self._json_file):
            self._habits = []
            return

        with open(self._json_file, "r", encoding="utf-8") as file: 
            try:
                data = json.load(file)
                self._habits = [Habits(item["name"], item["count"]) for item in data]
            except json.decoder.JSONDecodeError:
                self._habits = []
