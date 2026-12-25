# @app.get("/students")
# def get_students(limit: int):
#     return {"limit": limit}


# When you send this request:
# http://127.0.0.1:8000/students?limit=5


# FastAPI extracts 5 from the query string and passes it to the function.

# Understand the URL:
# /students?limit=5
# Path
# /students

# Query parameter
# limit=5

# The question mark (?) separates the path from the query string.
# Query parameters are commonly used for optional filtering, searching, sorting, pagination, and controlling API responses. 
#------------------------------------------------------------
from fastapi import FastAPI 
import pandas as pd 
app = FastAPI()
df=pd.read_csv(r'C:\Users\91709\Desktop\Ai Learning\20 - FastAPI\customers-100.csv')
@app.get('/')
def filter(country:str):
    coun=df[df['Country']==country] 
    if coun.empty:
        return {'msg':f'{country} is not found'}
    return coun.to_dict(orient='records')

