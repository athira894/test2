#python3 -m venv venv
#source venv/bin/activate

#pip install fastapi uvicorn




from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello FastAPI"}






#uvicorn main:app --reload