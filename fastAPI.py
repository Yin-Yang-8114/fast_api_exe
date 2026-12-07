# question 01 
"""
mkdir hello-api
cd hello-api
python -m venv .vene
.venv/Scripts/activate.ps1
pip install fastapi
pip install uvicorn

that all te downloads we downloading will not affect the rest of the computer 


"""

# question 02 

from fastapi import FastAPI

main= FastAPI()

@main.get("/")
def get_message():
    return {"message": "Hello from my first server!"}



"""
pythom -m uvicron main:main --reload
127.0.0.1:8000

"""



# question 03

"""
• (א) FastAPI ממיר את ה-dict ל-JSON
• (ב) הדפדפן שולח GET /
• (ג) הפונקציה home() מחזירה dict
• (ד) Uvicorn מקבל את הבקשה בפורט 8000
• (ה) FastAPI מוצא את הפונקציה שמתאימה ל-GET 

ב -> ד -< ה ->ג -< א
"""

# question 04
list1= [{"author":"GOD","text":"In the beginning of God's creation of the heavens and the earth"},{"author":"GOD","text":"2Now the earth was astonishingly empty, and darkness was on the face of the deep, and the spirit of God was hovering over the face of the water."},{"author":"GOD","text":"3And God said, Let there be light, and there was light."}]

@main.get("/quotes")
def get():
    return list1


@main.get("/quotes/count")
def count_quotes():
    return {"count": len(list1)}


# question 05

"""
UI של כל מה שיש לי בשרת שניתי עם אופציה לנסות והלארריץ את הדברים

"""

