from abc import ABC, abstractmethod
import time
import math

class Workout(ABC):

    def __init__(self):
        self.date = time.strftime("%m-%d-%Y %H:%M:%S", time.localtime())

    @abstractmethod
    def recordWorkout(self):
        pass

    def calcAverage(self, ints):
        timeSum = 0
        distSum = 0
        for i in ints:
            timeSum += self.timeFormat(i[0], True)
            distSum += i[1]
        avgSplit = round(timeSum / distSum * 500, 1)
        return (self.timeFormat(timeSum, False), distSum, self.timeFormat(avgSplit, False))


    # true: 15:00 to 900, false: 900 to 15:00
    @staticmethod
    def timeFormat(time, direction):
        """True: 15:00 to 900, False: 900 to 15:00"""
        if direction:
            if time.count(':') == 2:
                colpos1 = time.index(':')
                colpos2 = time.index(':', colpos1+1)
                total = float(time[colpos2+1:])
                total += int(time[colpos1+1:colpos2]) * 60
                total += int(time[:colpos1]) * 3600
            else:
                colpos = time.index(':')
                total = float(time[colpos+1:])
                total += int(time[:colpos]) * 60
            return total
        hours = int(time / 3600)
        time -= hours * 3600
        minutes = int(time / 60)
        seconds = round(time % 60, 1)
        if minutes < 10:
            minutes = "0" + str(minutes)
        if seconds < 10:
            seconds = "0" + str(seconds)
        if hours <= 0:
            return str(minutes) + ":" + str(seconds)
        return str(hours) + ":" + str(minutes) + ":" + str(seconds)

    @staticmethod
    def splitWattsConvert(data, direction):
        """True: 2:00 to 202.5, False: 202.5 to 2:00"""
        if direction:
            seconds = Workout.timeFormat(data, True)
            return round(2.8 / ((seconds / 500) ** 3), 1)
        seconds = round(math.cbrt(2.8 / data) * 500)
        return Workout.timeFormat(seconds, False)
    
    def __str__(self):
        s = ""
        s += f"Date: {self.date}\n"
        s += f"Average heart rate: {self.avgHr}\tMax heart rate: {self.maxHr}\n"
        if len(self.ints) > 1:
            s += f"Overall \t{self.intervalToString(self.avgInt)}\n"
        for k in range(len(self.ints)):
            if len(self.ints) > 1:
                s += f"Interval {k + 1} \n"
            s += self.intervalToString(self.ints[k])
        return s + "\n"
        