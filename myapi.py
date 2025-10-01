from typing import Optional
from fastapi import FastAPI, HTTPException, Path, Query
from fastapi.responses import RedirectResponse
import uvicorn
from pydantic import BaseModel


app = FastAPI()

students = {
    1 : {
        "name" : "ansh",
        "age" : 21,
        "year" : "12th"
    },
    2 : {
        "name" : "anshul",
        "age" : 20,
        "year" : "11th"
    }
}

class Student(BaseModel):
    name : str
    age : int
    year : str

class UpdateStudent(BaseModel):
    name : Optional[str] = None
    age : Optional[int] = None
    year : Optional[str] = None


@app.get("/")
def redirect_to_docs():
    return RedirectResponse(url="/docs")

@app.get("/data")
def return_data():
    return {"name" : "Anshul Sharma"}

@app.get("/get-students/{studentId}")
def get_student_by_id(studentId : int = Path(..., description="Enter the student id you want to fetch..")):
    if studentId not in students :
        raise HTTPException(status_code=404, details="Student not found !!")
    return students[studentId]

# None is used for making it optional, "..." is used for required 
# We can't use the required argument after the optional argument
# We can use * and then use any argument after it

@app.get("/get-students-using-name")
def get_student(name : str = Query(None, description="Enter the student name...")) :
    for student_id in students :
        if students[student_id]["name"] == name :
            return students[student_id]

    return { "Message" : "Student Not Found" }


@app.post("/create-student/{student_id}")
def create_student(student_id : int, student : Student):
    if student_id in students :
        return {"Message" : "Student already Exists"}
    
    students[student_id] = student
    return students[student_id]


@app.put("/update-student/{student_id}")
def update_student(student_id : int, student : UpdateStudent):
    if student_id not in students:
        return {"Message" : "Students does not exists" }


    if student.name != None :
        students[student_id].name = student.name
    if student.age != None :
        students[student_id].age = student.age
    if student.year != None :
        students[student_id].year = student.year

    return students[student_id]

@app.delete("/delete-student/{student_id}")
def delete_student(student_id : int):
    if student_id not in students:
        return {"Message" : "Student does not exists" }
    
    del students[student_id]
    return {"Message" : "Student deleted successfully" }


if __name__ == "__main__" :
    uvicorn.run("myapi:app", reload = True)