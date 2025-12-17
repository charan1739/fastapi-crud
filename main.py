from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

db = []

class Employee(BaseModel):
    id: int
    name: str 
    role: str 
    stipend: float

@app.post("/employees")
def create_employee(employee:Employee):
   db.append(employee)
   return employee

@app.get("/employees")
def get_all_employees():
    return db

@app.get("/employees/{emp_id}")
def get_employee(emp_id:int):
    for emp in db:
        if emp.id == emp_id:
            return emp
    
    raise HTTPException(status_code=404, detail="Employee Not Found")

@app.put("/employees/{emp_id}")
def update_employee(emp_id : int, updated_employee: Employee):
    for i, emp in enumerate(db):
        if emp.id == emp_id:
            db[i] = updated_employee
            return updated_employee

    raise HTTPException(status_code=404, detail="Employee not found")

@app.delete("/employees/{emp_id}")
def delete_employee(emp_id: int):
    for emp in db:
        if emp.id == emp_id:
            db.remove(emp)
            return {"message": "Employee deleted successfully"}
        
    raise HTTPException(status_code=404, detail="Employee Not Found")


