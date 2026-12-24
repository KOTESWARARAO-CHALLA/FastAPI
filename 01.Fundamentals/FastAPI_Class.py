from fastapi import FastAPI

# Display class information
help(FastAPI)

# Display available attributes and methods
print(dir(FastAPI))

# Display application instance attributes
app = FastAPI()
print(dir(app))