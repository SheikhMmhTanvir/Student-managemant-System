from fastapi import FastAPI
from pydantic import BaseModel, Field, validator
from fastapi.middleware.cors import CORSMiddleware

app=FastAPI(
    title="Student Management System",
    description="We want CRUD Oparation ",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
class Student(BaseModel):
    name:str=Field(..., min_length=5)
    ID:str
    Grade:str
    tax: float=None
    #Add custom validator. we can use { @validator and @root_validator}
    @validator('tax')
    def validate_tax(cls, v):
        if v is not None and v<0:
            raise ValueError("Tax can't be Nagetive value")
        return v
    @classmethod
    @validator("name")
    def validate_name(cls, nm):
        if len(nm)<5:
            raise ValueError("Increase ur name length")
        return nm
database=[]

#add new student in database
@app.post("/students")
def add_stu(student:Student):
    database.append(student.dict())
    return{
        "massage":"Student is Added Successfully",
        "Student":student
    }
#Print all object
@app.get("/students")
def get_stu():
    return {"Total Student": len(database),
            "Students": database}
#Create Filter upon grade
@app.get("/students/grade/{Grade}")
def ctgry(Grade:str):
    temp=[]
    for i in database:
        if i["Grade"]==Grade:
            temp.append(i)
    return {"total":f"Total [{Grade}] is {len(temp)}", "stuendt":temp}

#Create Filter upon ID
@app.get("/students/id/{ID}")
def search_id(ID:str):
    ans=[]
    for studentInfo in database:
        if studentInfo["ID"]==ID:
            return {"Massage":"Registerd Student", "Info":studentInfo}
#Edit existing object
@app.put("/students/{ID}")
def edit_student(ID: str, student:Student):
    for i in database:
        if i["ID"]==ID:
            i["name"]=student.name
            i["Grade"]=student.Grade
            i["tax"]=student.tax
            return{
                "Massage": "Student Information successfully updated",
                "Updated Info": i
            }
    return{"Massage":"Student Not found"}

#Delete from database
@app.delete("/student/id/{ID}")
def delete_entity(ID:str):
    for i in database:
        if i["ID"]==ID:
            database.remove(i)
            return {"Massage":f"Student ID {ID} is successfully deleted from Database"}
    return {"Massage":"Student Not found"}