from fastapi import FastAPI,HTTPException


main=  FastAPI()

# question 01 

students = [{"id":1,"name":"Chaim","age":22,"city":"JLM"},{"id":2,"name":"Mochamad","age":34,"city":"JLM"},{"id":3,"name":"Michael","age":32,"city":"TLV"}]


# @main.get("/students/{studend_id}")
# def get_student(studend_id:int):
#     for student in students:
#         if student["id"] == studend_id:
#             return student
#     else:
#         raise HTTPException(status_code=404, detail="Student not found")

# {"detail":"Not Found"}



# question 02 

@main.get("/students")
def get_studend_by_city(city=None):
    city_students= []
    if city:
        for student in students:
            if student["city"]== city:
                city_students.append(student)
        return(city_students)
    else:
        return students


# question 03 
"""
אני צריך ללמוד את זה לעומק אני לא יודע לענות על זה כרגע 

"""



# question 04 

"""

POST /students  {"name": "Noa", "age": "abc", "city": "Eilat"}
POST /students  {"name": "Noa", "age": 10, "city": "Eilat"}
POST /students  {"name": "Noa", "city": "Eilat"}
"""



# question 05 

@main.get("/students/stats")
def get_student_stats():
    average_age = 0
    for student in students:
        average_age += student["age"]
    return (f"number of studens {len(students)} average age is: {round(average_age/len(students),1)}")


@main.get("/students/{studend_id}")
def get_student(studend_id:int):
    for student in students:
        if student["id"] == studend_id:
            return student
    else:
        raise HTTPException(status_code=404, detail="Student not found")