import pymysql ,pandas as pd,os
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine ,text
load_dotenv() 
# databaase Connection using pymysql
connection=pymysql.connect(
    user=os.getenv('user'),
    password=os.getenv('pass'),
    host=os.getenv('host'),
    port=3306,
    database='pandas_db'
)
print('pymysql')
df=pd.read_sql('select * from employees',connection)
#excute database without pandas
cursor=connection.cursor()
cursor.execute('select * from employees')
records=cursor.fetchall()
print(records)

print(df)

#Database connection using sqlalchemy
print('sqlalchemy')
engine=create_engine(f'mysql+pymysql://{os.getenv('user')}:{os.getenv('pass')}@{os.getenv('host')}:{os.getenv('port')}/pandas_db')
df=pd.read_sql('select * from employees',engine)

#excute database without pandas
connection=engine.connect()
result=connection.execute(text("select * from employees"))
records=result.fetchone()
print(records)

# step-1:connection
# step-2:cursor (only for pymysql) 
# step-3:execute query
# step-4:fetch data from query