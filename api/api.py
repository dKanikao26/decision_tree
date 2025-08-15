import joblib
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel, Field, validator
from typing import Literal
from typing_extensions import Annotated

app = FastAPI()

class Item(BaseModel):
    Age: Annotated[int, Field(gt=0, lt=100)]
    Na_to_K: Annotated[float, Field(gt=0, lt=100)]
    sex: Literal['M', 'F']
    BP: Literal['HIGH', 'LOW', 'NORMAL']
    cholesterol: Literal['HIGH', 'NORMAL']

    @validator('sex')
    def validate_sex(cls, v, values):
        if v not in ['M', 'F']:
            raise ValueError("Invalid sex value, expect 'M' or 'F'")
        mapping = {'M': 0, 'F': 1}
        values['sex_encoded'] = mapping[v]
        return v

    @validator('BP')
    def validate_BP(cls, v, values):
        if v not in ['HIGH', 'LOW', 'NORMAL']:
            raise ValueError("Invalid BP value, expect 'HIGH', 'LOW' or 'NORMAL'")
        mapping = {'HIGH': 0, 'LOW': 1, 'NORMAL': 2}
        values['BP_encoded'] = mapping[v]
        return v

    @validator('cholesterol')
    def validate_cholesterol(cls, v, values):
        if v not in ['HIGH', 'NORMAL']:
            raise ValueError("Invalid cholesterol value, expect 'HIGH' or 'NORMAL'")
        mapping = {'HIGH': 0, 'NORMAL': 1}
        values['cholesterol_encoded'] = mapping[v]
        return v


@app.get("/")
def read_root():
    return {"message": "welcome to fast api"}


# Load your model here, e.g. with pickle or joblib
model = joblib.load('model/drug_tree_model.pkl')



@app.post("/predict")
def predict(item: Item):
    features = [
        item.Age,
        item.Na_to_K,
        item.sex_encoded,
        item.BP_encoded,
        item.cholesterol_encoded,
    ]
    drug_map = {0: 'DrugY', 1: 'drugA', 2: 'drugB', 3: 'drugC', 4: 'drugX'}



    prediction = model.predict([features])
    return {"prediction": drug_map[prediction[0]]}
