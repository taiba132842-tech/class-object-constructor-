class student:
    def __init__(self,name ,age,uni,cgpa):
        self.name = name
        self.age = age
        self.uni = uni
        self.cgpa = cgpa

student1 = student("Taiba",21,"umt",3.5)
student2 = student("Noor",28,"ucp",3.9)
student3 = student("Aisha",25,"umt",3.6)     
print(student1.name,student1.age,student1.uni,student1.cgpa) 
print(student2.name,student2.age,student2.uni,student2.cgpa) 
print(student3.name,student1.age,student3.uni,student3.cgpa)
    
