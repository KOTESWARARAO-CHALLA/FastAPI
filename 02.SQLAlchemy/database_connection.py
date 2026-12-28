import pymysql 
import os
from dotenv import load_dotenv
from sqlalchemy import create_engine ,text
load_dotenv()
engine=create_engine(f'mysql+pymysql://{os.getenv('user')}:{os.getenv('password')}@{os.getenv('host')}:{os.getenv('port')}/pandas_db')

connection=engine.connect()

result=connection.execute(text("select * from employees"))
records=result.fetchone()
print(records)