from fastapi import FastAPI

app = FastAPI()
@app.get("/predict")
def predict_model(age: int, sex:str):
    # below is a demo rule based model
    if age<15 or sex == 'F':
        return {'survived': 1}
    else:
        return {'survived': 0}
    
    #python -m uvicorn app:app --reload runnning the above command will start the server and you can test the API by going to http:// 
    # go aead and host a machine learning model using the above code and test it by sending a GET request to http://localhost:8000/predict?age=30&sex=M