#self parameter nhi hota static parameters main 
#behaviour change kr k output deta hah


class student:
    def __init__(self,name,marks):
        self.name = name
        self.marks = marks

    @staticmethod #detector
    def hello():
        print("hello")

    def get_avg(self):
        sum = 0
        for i in self.marks:
            sum += i
        print("hi", self.name, "your avg score is:",sum/3)
    
s1 = student("tahreem", [95, 90, 85])
s1.get_avg()
s1.hello()


