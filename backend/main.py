from fastapi import FastAPI

app = FastAPI(
    title="Between Cute Covers API",
    version="0.1.0"
)

@app.get("/")
def home():
    return {
        "message": "Between Cute Covers API Running"
    }