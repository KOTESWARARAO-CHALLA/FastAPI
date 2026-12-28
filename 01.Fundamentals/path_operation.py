from fastapi import FastAPI 
app = FastAPI()
@app.get('/')
def Home():
    return {'msg':'welcome to fastapi'}

# 1. @app.get("/") registers a GET path operation.
# 2. / represents the API path.
# 3. home() executes when the endpoint receives a matching GET request.
# 4. The function returns a Python dictionary.
# 5. FastAPI converts the dictionary into a JSON response.

#Decorator 
def display(func):
    def inner():
        print("before function execution")
        func()
        print("after function execution")
    return inner 

@display
def greet():
    print("FASTAPI IS RESTAPI DEVELOPMENT FRAMEWORK")

greet()
