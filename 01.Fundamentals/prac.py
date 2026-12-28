from fastapi import FastAPI 
import pandas as pd 
app = FastAPI()
df=pd.read_csv(r'C:\Users\91709\Desktop\Ai Learning\20 - FastAPI\customers-100.csv')
@app.get('/{id}')
def Customer(id:int):
    cust=df[df['Customer_Id']==id]
    if cust.empty:
        return {'msg':'Customer is not found'}
    return cust.to_dict(orient='records')[0]


