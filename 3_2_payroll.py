# Name: YOUR NAME | Roll No: YOUR ROLL NO | Unit 3 | Q3.2
class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id,self.name,self.department,self.base_salary=emp_id,name,department,base_salary
    def calculate_salary(self): return self.base_salary
    def display_info(self):
        print(self.emp_id,self.name,self.department,"Monthly salary:",self.calculate_salary())
class FullTimeEmployee(Employee):
    def __init__(self,*args,hra,da,bonus): super().__init__(*args); self.hra,self.da,self.bonus=hra,da,bonus
    def calculate_salary(self): return self.base_salary+self.hra+self.da+self.bonus
class PartTimeEmployee(Employee):
    def __init__(self,*args,hourly_rate,hours): super().__init__(*args); self.hourly_rate,self.hours=hourly_rate,hours
    def calculate_salary(self): return self.hourly_rate*self.hours
class Intern(Employee):
    def __init__(self,*args,stipend,attendance): super().__init__(*args); self.stipend,self.attendance=stipend,attendance
    def calculate_salary(self): return self.stipend*self.attendance/100
staff=[
 FullTimeEmployee(1,"Asha","IT",30000,hra=6000,da=3000,bonus=2000),
 PartTimeEmployee(2,"Ravi","Sales",0,hourly_rate=300,hours=60),
 Intern(3,"Mina","IT",0,stipend=10000,attendance=90)
]
total=0
print("MONTHLY PAYROLL")
for e in staff:
    e.display_info(); total+=e.calculate_salary()
print("Total expenditure:",total)
