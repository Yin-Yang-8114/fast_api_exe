from fastapi import FastAPI



main= FastAPI()

produces= [1,2,3,4,5]



@main.put("/products/{id}")
def put(id:int,name,active:bool=True):
    if active:
        produces[id]= name
    return produces






# @main.get("/products/{id}")
# def get(id:int):
#     return produces[id]




# @main.get("/products")
# def get(id:int):
#     return produces[id]





