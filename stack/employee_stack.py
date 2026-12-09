class Employee:
    def __init__(self):
        self.stack = []

    def push(self, name,salary,designation):
        employee = {"Name":name,"Salary":salary,"Designation":designation}
        self.stack.append(employee)
        
    def pop(self):
        if not self.stack:
            return None
        remove = [x for x in self.stack if x["Salary"]<25000]
        self.stack = [x for x in self.stack if x["Salary"]>=25000]
        return remove
    def display(self):
        if not self.stack:
            return None
        highest=max([x["Salary"]for x in self.stack])
        return highest
        
e = Employee()
e.push("a",25000,"mca")
e.push("b",30000,"bca")
e.push("c",22000,"it")
e.push("d",44000,"mca")
e.push("e",34000,"bca")
e.push("f",45000,"mc")
e.push("g",32000,"bca")
print(e.stack)

print("salary < 25000 remove it:",e.pop())
print("show highest salry:",e.display())