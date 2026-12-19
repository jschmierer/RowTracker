import random

class Team():

    def __init__(self, coach, name):
        self.headcoach = coach
        self.othercoaches = []
        self.athletes = []
        self.name = name
        self.joincode = self.headcoach.lastname + str(random.randint(100, 999))
        self.coachjoincode = str(random.randint(10000000, 99999999))
        self.sched = {}

    def addCoach(self, coach):
        """Adds a new coach to the team."""
        self.othercoaches.append(coach)

    def addAthlete(self, athlete):
        self.athletes.append(athlete)

    def genCoachCode(self, coach):
        # extra layer of protection
        if coach == self.headcoach:
            self.coachjoincode = str(random.randint(10000000, 99999999))
        return self.coachjoincode

    def addWorkoutToSched(self, workout, date):
        if date in self.sched:
            self.sched[date].append(workout)
        self.sched[date] = [workout]
        return

    def findDateWorkout(self, date):
        if len(self.sched[date]) == 1:
            print(f"The workout for {date} is {self.sched[date]}.")
        else:
            print(f"The workouts for {date} are: \n")
            for workout in self.sched[date]:
                print(workout)
        return self.sched[date]

    def __str__(self):
        s = ""
        s += f"Team name: {self.name}\n"
        s += f"Join code: {self.joincode}\n"
        s += f"Head coach: {self.headcoach.name}\n"
        if len(self.othercoaches) > 0:
            s += "Other coaches: "
            for coach in self.othercoaches:
                s += f"{coach.name}, "
            s = s[:-2]
        if len(self.athletes) > 0:
            s += "Athletes: "
            for athlete in self.athletes:
                s += f"{athlete.name}, "
            s = s[:-2]
        s += "Current workout schedule: \n" 
        for date, workouts in self.sched.items():
            s += f"{date} : "
            for workout in workouts:
                s += f"{workout}"
        return s
    