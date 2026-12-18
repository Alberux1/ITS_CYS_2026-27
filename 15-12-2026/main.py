from fastapi import FastAPI, HTTPException, Query

#crezione dell'app FastAPI

app = FastAPI(
    title="Esercizio FastAPI",
    description="Esercizio di esempio FastAPI",
    version="1.0.0"
)


@app.get("/")
def home():
    return {"message": "Benvenuto nell'esercizio FastAPI!"}



if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=False)