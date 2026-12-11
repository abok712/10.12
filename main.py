from fastapi import FastAPI
import uvicorn
from fastapi.middleware.cors import CORSMiddleware

students = [{'name': 'rdn_name', 'age': 18}]

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_methods=['*'],
    allow_headers=['*']
)

@app.get("/items")
def get_std():
    return students

@app.post("/items")
def add_items(name: str, age: int):
    students.append({'name': name, 'age': age})
    return students

if __name__ == '__main__':
    uvicorn.run(app, host='127.0.0.1', port=8000)