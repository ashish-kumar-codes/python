class employee:
    salary=12000000
    language="python"

    def getinfo(self):
        print(f"the language is {self.language}. The salary is {self.salary}")
    
    @staticmethod #sometime we use a function that does not use the (self) parameter
    def greet():
        print("GOOD MORNING")

ashish=employee()
# ashish.name="ashish singh"              #this is a object attribute
# ashish.language="javascript"
# print(ashish.name,ashish.salary,ashish.language)

ashish.greet()
ashish.getinfo()  
