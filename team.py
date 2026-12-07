import random

class Team():

    def __init__(self, coach, name=""):
        self.name = name
        self.headcoach = coach
        self.joincode = self.headcoach.lastname + str(random.randint(100, 999))

    def __str__(self):
        s = ""
        s += f"Team name: {self.name}\n"
        s += f"Join code: {self.joincode}\n"
        s += f"Head coach: {self.headcoach.name}\n"
        return s
    