from user import User

class Athlete():
    def __init__(self, u, p, a, fn, ln):
        super().__init__(u, p, a, fn, ln)
        self.teams = []

    def joinTeam(self, team, joincode=""):
        if len(joincode) == 0:
            joincode = input("Enter the join code: ")
        if joincode == team.joincode:
            team.addAthlete(self)
            self.teams.append(team)
            print(f"Successfully joined {team.name}!")
        else:
            print("Wrong join code!")
        return