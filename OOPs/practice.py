class student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    def get_avg(self):
        sum = 0
        for i in self.marks:
            sum += i
        return sum/3
    
s1 = student("tahreem", [95, 90, 85])
print(s1.get_avg())
