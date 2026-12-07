from workout import Workout
from timedworkout import TimedWorkout
from distancedworkout import DistancedWorkout

# stores many workouts, in a list
class StatsDash():

    def __init__(self, workouts=[]):
        self.workouts = workouts

    def addWorkout(self):
        type = input("Timed or distance? [t/d] ")
        if type == "t":
            workout = TimedWorkout()
        else:
            workout = DistancedWorkout()
        workout.recordWorkout()
        self.workouts.append(workout)


    def printWorkout(self, i):
        self.workouts[i].printWorkout()


    def printLastWorkout(self):
        self.workouts[-1].printWorkout()

    def printAllWorkouts(self):
        for workout in self.workouts:
            workout.printWorkout()

    def printWorkoutTypes(self, ifprint):
        printed = []
        for i in range(len(self.workouts)):
            workout = self.workouts[i]
            if isinstance(workout, TimedWorkout):
                x = 0
            else:
                x = 1
            toprint = ""
            if not workout.isVariable and len(workout.ints) > 1:
                toprint = str(len(workout.ints)) + " x " + str(workout.ints[0][x])
            else:
                for j in range(len(workout.ints)):
                    interval = workout.ints[j][x]
                    if j == len(workout.ints) - 1:
                        toprint += interval
                    else:
                        toprint += interval + ", "
            if toprint in printed:
                continue
            if ifprint:
                print("Type " + str(i+1) + ": " + toprint)
            printed.append(toprint)
        return printed

    # show all types of workout so user can pick one
    # search through workout list to find all workouts of that type
    # select best one
    # print it
    def findBestWorkout(self):
        print("Which workout type would you like to find?")
        self.printWorkoutTypes(True)
        num = int(input("Enter workout type here: "))
        workout = self.workouts[num - 1]
        # best is first index of that workout type
        best = num - 1
        type = isinstance(workout, TimedWorkout)
        if type:
            x = 0
        else:
            x = 1
        # look through all other workouts
        for i in range(num, len(self.workouts)):
            otherworkout = self.workouts[i]
            # if it is the same type of workout as the one we're looking for (timed/distance)
            if isinstance(otherworkout, TimedWorkout) == type:
                # if it is the same time/distance as the one we're looking for
                if workout.avgInt[x] == otherworkout.avgInt[x]:
                    otherworkout.printWorkout()
                    print(otherworkout.avgInt)
                    print(Workout.timeFormat(otherworkout.avgInt[2], True))
                    print(Workout.timeFormat(workout.avgInt[2], True))
                    # if the split of this new one is better than split of current one
                    if Workout.timeFormat(otherworkout.avgInt[2], True) < Workout.timeFormat(workout.avgInt[2], True):
                        best = i
        bestworkout = self.workouts[best]
        print("Here's your PR for that workout:")
        bestworkout.printWorkout()

    def dateToDays(date):
        """Returns total days for a date inputted in MM-DD-YYYY"""
        month = int(date[:2])
        day = int(date[3:5])
        year = int(date[6:10])
        total = day
        total += (year - 1) * 365
        total += (month - 1) * 30
        return total

    def validDate(s):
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
        

    
    def findWorkout(self):
        print("Enter the workout you are searching for, the date, or date range: ")
        typ = input("Entering a date (or range), or workout name? [d/w]").strip()
        if typ == 'd':
            print("Date format: MM-DD-YYYY or range MM-DD-YYYY - MM-DD-YYYY")
            s = input().strip()
            while not StatsDash.validDate(s):
                s = input("Not a valid date or range. Try again: ").strip()
            l = []
            date1 = s[:10]
            total1 = StatsDash.dateToDays(date1)
            if len(s) > 10:
                date2 = s[-10:]
                total2 = StatsDash.dateToDays(date2)
                #print(total1, total2)
            else:
                total2 = total1
            for i in range(len(self.workouts)):
                curdate = self.workouts[i].date[:10]
                #print(curdate)
                curtotal = StatsDash.dateToDays(curdate)
                #print(curtotal)
                if curtotal > total2:
                    break
                # check if month, day, and year within date range
                if total1 <= curtotal <= total2:
                    l.append(self.workouts[i])
                    #print("Accepted date: " + curdate)
            return l
        # if searching by workout type:
        else:        
            print("Workout format: <intervals> x <distance/time> or <distance/time> or <interval 1 distance/time>, <interval 2 distance/time>, ...")
            types = self.printWorkoutTypes(False)
            # TO DO
            # make this work
            # loop through list of types to see if inputted type matches

            if s in types:
                l.append()
            print(types)



