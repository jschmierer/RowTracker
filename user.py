from statsdash import StatsDash

class User():

    def __init__(self, u, p, a, fn, ln):
        self.user = u
        self.password = p
        self.age = a
        self.firstname = fn
        self.lastname = ln
        self.name = f"{fn} {ln}"
        self.sd = StatsDash()

    def setUser(self, u):
        self.user = u

    def getUser(self):
        return self.user
    
    def setPass(self, p):
        self.password = p

    def getPass(self):
        return self.password

    def setAge(self, a):
        self.age = a

    def getAge(self):
        return self.age


    def getName(self):
        return self.name

    def __str__(self):
        s = ""
        s += self.name + ",\t"
        s += self.user + ",\t"
        s += self.password + ",\t"
        s += str(self.age) + ",\t"
        return s