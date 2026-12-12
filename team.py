import random

class Team():

    def __init__(self, coach, name):
        self.headcoach = coach
        self.othercoaches = []
        self.name = name
        self.joincode = self.headcoach.lastname + str(random.randint(100, 999))
        self.coachjoincode = str(random.randint(10000000, 99999999))

    def addCoach(self, coach):
        """Adds a new coach to the team."""
        self.othercoaches.append(coach)

    def genCoachCode(self, coach):
        # extra layer of protection
        if coach == self.headcoach:
            self.coachjoincode = str(random.randint(10000000, 99999999))
        return self.coachjoincode

    def __str__(self):
        s = ""
        s += f"Team name: {self.name}\n"
        s += f"Join code: {self.joincode}\n"
        s += f"Head coach: {self.headcoach.name}\n"
        if len(self.othercoaches) > 0:
            s += "Other coaches: "
            for coach in self.othercoaches:
                s += f"{coach.name}, "
        if len(self.othercoaches) == 1:
            s = s[:-2]
        return s
    