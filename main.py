from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI(
    title="Student Management System",
    description="We want CRUD Oparation ",
    version="1.0.0"
)
class Student(BaseModel):
    name:str
    ID:str
    Grade:str
database=[]

@app.post("/students")
def add_stu(student:Student):
    database.append(student.dict())
    return{
        "massage":"Student is Added Successfully",
        "Student":student
    }

@app.get("/students")
def get_stu():
    return {"Total Student": len(database),
            "Students": database}
#Create Filter upon grade
@app.get("/students/{Grade}")
def ctgry(Grade:str):
    temp=[]
    for i in database:
        if i["Grade"]==Grade:
            temp.append(i)
    return {"total":f"Total [{Grade}] is {len(temp)}", "stuendt":temp}

#Create Filter upon ID
@app.get("/stuents/{ID}")
def search_id(ID:str):
    ans=[]
    for studentInfo in database:
        if studentInfo["ID"]==ID:
            return {"Massage":"Registerd Student", "Info":studentInfo}