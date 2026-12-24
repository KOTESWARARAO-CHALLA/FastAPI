'''Step 3 – Understand the basic syntax
@app.get("/students/{student_id}")
def get_student(student_id: int):
    return {"student_id": student_id}


Explanation:
Code	Purpose
/students/{student_id}	Dynamic URL path
{student_id}	Path parameter placeholder
student_id: int	Declares parameter as integer
return	Returns the received value
-----------------------------------------------------------'''

from fastapi import FastAPI, HTTPException
import pandas as pd 
df=pd.read_csv(r'C:\Users\91709\Desktop\Ai Learning\20 - FastAPI\customers-100.csv')
app = FastAPI()

@app.get('/customers/{id}')
def get_customer(id:int): 
    customer=df[df['Customer_Id']==id]
    if customer.empty:
        return {'msg':'customer is not found'}
    return customer.to_dict(orient="records")[0]


# from fastapi import FastAPI, HTTPException
# import pandas as pd

# df = pd.read_csv(r"C:\Users\91709\Desktop\Ai Learning\20 - FastAPI\customers-100.csv")
# app = FastAPI()

# @app.get("/customers/{id}")
# def get_customer(id: int):
#     result = df[df["Customer_Id"] == id]
#     if result.empty:
#         raise HTTPException(status_code=404, detail="Customer not found")
#     return result.to_dict(orient="records")[0]
