
from fastapi import FastAPI
from pydantic import BaseModel, Field
import pandas as pd
import joblib
from fastapi.middleware.cors import CORSMiddleware

# Initialize FastAPI
app = FastAPI(
    title="House Rent Prediction API",
    description="ML-based House Rent Prediction",
    version="1.0"
)

# CORS Middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


# Load trained ML Pipeline
model = joblib.load("house_rent.pkl")


# Top 10 Floor Categories from training dataset
top_floor = [
    '1 out of 2',
    'Ground out of 2',
    '2 out of 3',
    '2 out of 4',
    '1 out of 3',
    '3 out of 4',
    'Ground out of 3',
    '1 out of 4',
    'Ground out of 1',
    '1 out of 1'
]


# Pydantic Input Schema
class HouseData(BaseModel):

    BHK: int = Field(gt=0)
    Size: float = Field(gt=0)
    Bathroom: float = Field(gt=0)

    Floor: str

    Area_Type: str = Field(alias="Area Type")
    Area_Locality: str = Field(alias="Area Locality")
    City: str

    Furnishing_Status: str = Field(alias="Furnishing Status")

    Tenant_Preferred: str = Field(alias="Tenant Preferred")
    Point_of_Contact: str = Field(alias="Point of Contact")


    class Config:
        populate_by_name = True


# Home Route
@app.get("/")
def home():

    return {
        "message": "Welcome to House Rent Prediction API",
        "status": "API is running"
    }


# Prediction Route
@app.post("/predict")
def predict_rent(data: HouseData):

    # Convert input into dictionary
    input_data = data.model_dump(by_alias=True)

    # Floor Feature Engineering
    if input_data["Floor"] in top_floor:
        input_data["Group_floor"] = input_data["Floor"]
    else:
        input_data["Group_floor"] = "Other"

    # Remove original Floor column
    input_data.pop("Floor")

    # Convert into DataFrame
    df = pd.DataFrame([input_data])

    # Arrange columns according to training features
    df = df[
        [
            'Size',
            'BHK',
            'Bathroom',
            'Furnishing Status',
            'Area Type',
            'Area Locality',
            'City',
            'Tenant Preferred',
            'Point of Contact',
            'Group_floor'
        ]
    ]

    # Make Prediction
    prediction = model.predict(df)

    # Extract predicted rent
    predicted_rent = float(prediction[0])

    return {
        "Predicted_Rent": round(predicted_rent, 2),
        "Currency": "INR"
    }
