from typing import List
from sqlalchemy import ForeignKey, Integer, String, Boolean, DateTime
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from datetime import datetime
class Base(DeclarativeBase):
    pass

class User(Base):
    __tablename__ = "users"

    id:Mapped[int] = mapped_column(primary_key=True)
    username:Mapped[str] = mapped_column(String, unique=True)
    email:Mapped[str] = mapped_column(String, unique=True)
    password:Mapped[str] = mapped_column(String)
    created_at:Mapped[datetime] = mapped_column(DateTime, default=datetime.now())
    
    trips = relationship("Trip", back_populates="user") 
    requests = relationship("CompanionRequest", back_populates="user")

class Trip(Base):
    __tablename__ = "trips"

    id:Mapped[int] = mapped_column(primary_key=True)
    stand_location:Mapped[str] = mapped_column(String, nullable=False)
    end_location:Mapped[str] = mapped_column(String, nullable=False)
    date:Mapped[datetime] = mapped_column(DateTime)
    seats_available:Mapped[int] = mapped_column(Integer, nullable=True)
    description:Mapped[str] = mapped_column(String, nullable=True)
    created_at:Mapped[datetime] = mapped_column(DateTime, default=datetime.now())

    user_id:Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)

    user = relationship(User, back_populates="trips")


class CompanionRequest(Base):
    __tablename__ = "companionrequests"

    id:Mapped[int] = mapped_column(primary_key=True)
    stand_location:Mapped[str] = mapped_column(String, nullable=False)
    end_location:Mapped[str] = mapped_column(String, nullable=False)
    date:Mapped[datetime] = mapped_column(DateTime)
    description:Mapped[str] = mapped_column(String, nullable=True)
    created_at:Mapped[datetime] = mapped_column(DateTime, default=datetime.now())

    user_id:Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)

    user = relationship(User, back_populates="requests")
