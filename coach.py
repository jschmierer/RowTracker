from user import User
from team import Team

class Coach(User):
    
    def __init__(self, u, p, a, fn, ln):
        super().__init__(u, p, a, fn, ln)
        # if team has 'h', coach is head of that team. if 'c', regular coach
        self.teams = {}

    def createTeam(self, name=""):
        if len(name) == 0:
            name = input("What should the team name be? ")
        team = Team(self, name)
        self.teams[team] = "h"
        return team

    def addCoachToTeam(self, team):
        if self.teams[team] == "h":
            print(f"Join code is {team.genCoachCode(self)}")
            return
        print("Not head coach! Can't add other coaches")
        return

    def joinTeam(self, team, joincode=""):
        if len(joincode) == 0:
            joincode = input("Enter the join code: ")
        if joincode == team.coachjoincode:
            team.addCoach(self)
            self.teams[team] = "c"
            print(f"Successfully joined {team.name}!")
        else:
            print("Wrong join code!")
        return

    def addWorkoutToSched(self, team, workout, date):
        team.addWorkoutToSched(workout, date)
        return

    def __str__(self):
        s = super().__str__()
        s += "\n"
        for team, role in self.teams.items():
            if role == 'h':
                s += "Head Coach\n"
            s += team.__str__()
            s += "\n"
        return s