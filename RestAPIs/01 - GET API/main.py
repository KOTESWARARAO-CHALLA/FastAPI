from fastapi import FastAPI
app=FastAPI()
@app.get('/')
def Home():
    return {'msg':"welcome to KR world"}

@app.get('/employees')
def Employee():
    return{
        'Employee_ID':"E1",
        'Employee_Name':"Kotesh",
        'Department':'IT',
        'Designation':'Junior software developer',
        'Salary':30000
    }
