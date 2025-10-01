from fastapi import FastAPI, HTTPException, Path, Query
from fastapi.responses import RedirectResponse
import uvicorn



app = FastAPI()

students = {
    1 : {
        "name" : "ansh",
        "age" : 21,
        "class" : "12th"
    },
    2 : {
        "name" : "anshul",
        "age" : 20,
        "class" : "11th"
    }
}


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

if __name__ == "__main__" :
    uvicorn.run("myapi:app", reload = True)