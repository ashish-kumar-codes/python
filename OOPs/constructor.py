class employee:
    salary=12000000
    language="python"

    def __init__(self,name,salary,language):#dunder method which is automatically called
        self.name=name
        self.salary=salary
        self.language=language
        print("i am creating a object")

    def getinfo(self):
        print(f"the language is {self.language}. The salary is {self.salary}")
    
    @staticmethod #sometime we use a function that does not use the (self) parameter
    def greet():
        print("GOOD MORNING")

ashish=employee("ASHISH",1500000,"cpp")
ashish.greet()
ashish.getinfo()  
