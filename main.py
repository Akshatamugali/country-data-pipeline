
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from database import CountryDatabaseManager


app = FastAPI(
    title="Country Data API",
    description="Country data management REST API",
    version="1.0"
)


db = CountryDatabaseManager()


class Country(BaseModel):

    name: str = Field(min_length=1)

    capital: str = Field(min_length=1)

    population: int = Field(ge=0)

    area: float = Field(ge=0)


# HOME
@app.get("/")
def home():

    return {
        "message": "Welcome to Country Data API",
        "documentation": "/docs"
    }


# GET ALL COUNTRIES
@app.get("/countries")
def get_all_countries():

    return db.get_all_countries()


# GET SINGLE COUNTRY
@app.get("/countries/{country_name}")
def get_country(country_name: str):

    country = db.get_country(country_name)

    if country is None:

        raise HTTPException(
            status_code=404,
            detail="Country not found"
        )

    return country


# CREATE COUNTRY
@app.post("/countries", status_code=201)
def create_country(country: Country):

    existing = db.get_country(country.name)

    if existing:

        raise HTTPException(
            status_code=409,
            detail="Country already exists"
        )

    db.insert_country(country.model_dump())

    return {
        "message": "Country created successfully",
        "country": country.model_dump()
    }


# UPDATE COUNTRY
@app.put("/countries/{country_name}")
def update_country(
    country_name: str,
    country: Country
):

    existing = db.get_country(country_name)

    if existing is None:

        raise HTTPException(
            status_code=404,
            detail="Country not found"
        )

    if country.name != country_name:

        raise HTTPException(
            status_code=400,
            detail="Country name cannot be changed"
        )

    db.update_country(
        country_name,
        country.model_dump()
    )

    return {
        "message": "Country updated successfully"
    }


# DELETE COUNTRY
@app.delete("/countries/{country_name}")
def delete_country(country_name: str):

    deleted = db.delete_country(country_name)

    if not deleted:

        raise HTTPException(
            status_code=404,
            detail="Country not found"
        )

    return {
        "message": "Country deleted successfully"
    }
