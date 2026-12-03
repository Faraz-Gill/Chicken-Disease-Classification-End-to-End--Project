from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from cnnClassification.pipeline.predict import PredictionPipeline
import uvicorn
import os


app = FastAPI()

# Allow frontend access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    file_path = file.filename

    with open(file_path, "wb") as buffer:
        contents = await file.read()
        buffer.write(contents)

    obj = PredictionPipeline(file_path)
    result = obj.predict()

    return result


# if __name__ == "__main__":
#     uvicorn.run(app, host="0.0.0.0", port=8080)

