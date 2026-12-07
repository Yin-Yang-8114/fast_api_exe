# question 01 

"""

1. מזהה הסטודנט שרוצים לקבל.
2. סינון סטודנטים לפי עיר.
3. השם והגיל של סטודנט חדש.
4. כמה תוצאות להחזיר בעמוד.
5. הנתונים המעודכנים של סטודנט קיים.


1. quary / path 
2. quary
3. body
4. quary
5. body
"""



# question 02

"""
https://api.kodkod.dev/students/7/grades?semester=2&limit=5
https:- protocol
//api.kodkod.dev - domain
/students/7/grades - path
?semester=2 - quary 1
&limit=5 - quary 2
"""


# question 03 

"""
https://api.x.com/stodent?city=Haifa
https://api.x.com/stodent?city=Haifa&LIMIT=10
https://api.x.com/stodent/7
https://api.x.com/stodent/7?semester=1

"""


# question 04

"""
PUT /students/7?notify=true -> path and quary param
Content-Type: application/json - header
 
{"name": "Dana Cohen", "age": 25} - body 

למהכל נתון נמצא במקום שלו:
נתחיל מהתחלה: 
בשנת 1994 ישב לו בביתו Tim Berners-Lee 
וחשב איך אפשר ליצור פרוטוקול שיכול לזהות משאבים ברשת לפי מזהה ייחודי או משהו כזה, 
ואז הוא החליט ליצור URL שקיבל תקן ב94 או לפני אני לא זוכר
ואיך שהוא נריה החליט שזה קשור לREST API 
ולכן הנה מה שהבנתי על REST API 
תודה רבה לאתר red hat 
A REST API is an application programming interface (API) that follows the design principles of the REST architectural style. REST is short for representational state transfer, and is a set of rules and guidelines about how you should build a web API.
עכשיו תגידו לי האם יש קשר בין הדברים

מסביר איזה סוג של מידע חוזר בשביל טיפול נכון בכך 

"""

# question 05


"""
1. GET /students?id=7 אין בעיה העולם מטומטם 
2. GET /students/city/Haifa זה לא בשאלה ה נצתניב 
3. GET /login?user=dana&password=1234 בעיה אבטחת מידע ב"מ וכו'
4. GET /search?q=rock & roll אסור רווחים

1. GET /students/7
2. GET /students?city=Haifa
3. GET /login?user=dana -> body password=1234 צריך להרביץ לו על הסיסמה BTW
4. GET /search?q=rock%20&%20roll אם אני לא טועם %20 זה רווח 

"""