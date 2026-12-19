from timedworkout import TimedWorkout
from distancedworkout import DistancedWorkout
from customworkout import CustomWorkout
from statsdash import StatsDash
from user import User
from team import Team
from coach import Coach


guy = Coach("jschmierer", "password", 25, "Jakob", "Schmierer")
guyteam = guy.createTeam("Super Rowers 2")
#print(guy)

dude = Coach("fred850", "password", 43, "Fred", "Smith")
dudeteam = dude.createTeam("Awesome Boats")
#print(dude)

"""guy.addCoachToTeam(guyteam)
dude.joinTeam(guyteam)

print()

dude.addCoachToTeam(dudeteam)
guy.joinTeam(dudeteam)

print() 

print(guy)
print(dude)
print(guyteam)
print()
print(dudeteam)"""

workout1 = TimedWorkout([("15:00", 4000, "1:40")])
workout2 = DistancedWorkout([("45:00", 10000, "2:15"), ("50:00", 10000, "2:30")])
guy.addWorkoutToSched(guyteam, workout1, "12-25-2026")
guy.addWorkoutToSched(guyteam, workout2, "12-27-2026")
print(guyteam)

"""def validDate(s):
        thirty = (4, 6, 9, 11)
        if '-' not in s:
            return False
        if len(s) < 10:
            return False
        elif len(s) > 10:
            if len(s) != 23:
                return False
            if s[15] != '-' or s[18] != '-':
                return False
        if s[2] != '-' or s[5] != '-':
            return False 
        for i in range(len(s)):
            if i == 2 or i == 5:
                continue
            if ord(s[i]) < 48 or ord(s[i]) > 57:
                return False
        if int(s[:2]) > 13:
            return False
        if int(s[:2]) in thirty:
            if int(s[3:5]) > 30:
                return False
        if int(s[:2]) == 2:
            if int(s[3:5]) > 28:
                return False
        else:
            if int(s[3:5]) > 31:
                return False
        return True

s = input().strip()
while not validDate(s):
    print("Invalid!")
    s = input()
print("Valid")"""

"""user = User("jschmierer", "password10", 17, "Jakob", "Schmierer")

#user.sd.addWorkout()
#user.sd.printAllWorkouts()

sd = StatsDash([TimedWorkout([("15:00", 4000, "1:40")]), DistancedWorkout([("45:00", 10000, "2:15"), ("50:00", 10000, "2:30")]), TimedWorkout([("15:00", 4300, "1:44.7")]),  TimedWorkout([("1:20:00", 21818, "1:50"), ("1:40:00", 26087, "1:55"), ("2:00:00", 30000, "2:00")], True), TimedWorkout([("15:00", 4700, "1:35.7")])])
#sd.addWorkout()
#sd.printAllWorkouts()
#print(sd.findWorkout())
#sd.findBestWorkout()

print(sd.findWorkout())"""
