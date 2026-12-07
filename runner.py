from timedworkout import TimedWorkout
from distancedworkout import DistancedWorkout
from customworkout import CustomWorkout
from statsdash import StatsDash
from user import User
from team import Team

guy = User("jschmierer", "password", 25, "Jakob", "Schmierer")
team = Team(guy, "Super Rowers")
print(team)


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

user = User("jschmierer", "password10", 17, "Jakob", "Schmierer")

#user.sd.addWorkout()
#user.sd.printAllWorkouts()

sd = StatsDash([TimedWorkout([("15:00", 4000, "1:40")]), DistancedWorkout([("45:00", 10000, "2:15"), ("50:00", 10000, "2:30")]), TimedWorkout([("15:00", 4300, "1:44.7")]),  TimedWorkout([("1:20:00", 21818, "1:50"), ("1:40:00", 26087, "1:55"), ("2:00:00", 30000, "2:00")], True), TimedWorkout([("15:00", 4700, "1:35.7")])])
#sd.addWorkout()
#sd.printAllWorkouts()
#print(sd.findWorkout())
#sd.findBestWorkout()

print(sd.findWorkout())
