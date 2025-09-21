from datetime import datetime, timedelta
from typing import Optional
from fastapi import FastAPI, Depends, HTTPException, status
from auth_bearer import JWTBearer
from database import get_db, engine
from models import Base, User, Trip, CompanionRequest
from schemas import (UserCreateSchema, UserLoginSchema, UserSchema, 
TripCreateSchema, TripSchema, RequestCreateSchema, RequestSchemas)
import uvicorn
from utils import check_user, hash_password, verify_password
from auth_handler import generate_token, decode_jwt



app = FastAPI()


def get_user_id_from_token(token: str):
    decoded = decode_jwt(token)
    if not decoded or "user_id" not in decoded:
        raise HTTPException(status_code=401, detail="Invalid or expired token")
    return decoded["user_id"]


@app.post("/register", tags=["user"])
async def create_user(data:UserCreateSchema, db=Depends(get_db)):
    user_exists = check_user(data)
    if user_exists:
        return HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="User already exists")
    password_hash = hash_password(data.password)
    user = User(username = data.username, email = data.email, password = password_hash)
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


@app.post("/login", tags=["user"])
async def login(data:UserLoginSchema, db = Depends(get_db)):
    user = check_user(data)
    if not user or not verify_password(data.password, user.password):
        return HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials")
    return generate_token(user.id)


@app.post("/trips", tags=["trips"])
async def add_trip(data:TripCreateSchema, db = Depends(get_db), token = Depends(JWTBearer())):
    user_id = get_user_id_from_token(token)

    trips = Trip(stand_location = data.stand_location, end_location = data.end_location, 
                 date = data.date,seats_available = data.seats_available, description = data.description, user_id = user_id)

    db.add(trips)
    db.commit()
    db.refresh(trips)
    return trips

@app.get("/get_trips", response_model=list[TripSchema], tags=["trips"])
async def get_trips(db = Depends(get_db)):
    trip = db.query(Trip).all()
    return trip


@app.delete("/{trip_id}", status_code=204, tags=["trips"])
async def delete_trip(trip_id:int, db= Depends(get_db)):
    trip = db.query(Trip).filter(Trip.id == trip_id).first()
    if not trip:
        raise HTTPException(status_code=404, detail="Trip not found")
    db.delete(trip)
    db.commit()


@app.post("/companionrequests", tags=["companionrequests"])
async def add_request(data:RequestCreateSchema, db=Depends(get_db), token=Depends(JWTBearer())):
    user_id = get_user_id_from_token(token)

    requests = CompanionRequest(stand_location = data.stand_location, end_location = data.end_location,
                                 date = data.date,description = data.description, user_id = user_id)
    db.add(requests)
    db.commit()
    db.refresh(requests)
    return requests


@app.get("/get_request", response_model=list[RequestSchemas], tags=["companionrequests"])
def get_requests(db = Depends(get_db)):
    requests = db.query(CompanionRequest).all()
    return requests

@app.delete("/{request_id}", status_code=204, tags=["companionrequests"])
def delete_trip(request_id:int, db= Depends(get_db)):
    request = db.query(CompanionRequest).filter(CompanionRequest.id == request_id).first()
    if not request:
        raise HTTPException(status_code=404, detail="Request not found")
    db.delete(request)
    db.commit()



if __name__ == "__main__":
    Base.metadata.create_all(bind = engine)
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
