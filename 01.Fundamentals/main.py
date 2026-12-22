from fastapi import FastAPI 
std=FastAPI(
    title='Student API',
    description="this is student API"
)
@std.get('/')
def Home():
    return {'msg':'Welcome to student API'}

emp=FastAPI(
    title="employee API"
)
@emp.get('/')
def Home():
    return {'msg':"Welcome to Employee API"}