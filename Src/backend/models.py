from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from enum import Enum


class Book(BaseModel):
    id: int
    isbn: str
    title: str
    author: str
    publisher: Optional[str] = None
    publishedYear: Optional[int] = None
    isAvailable: bool = True

class LoanStatus(str, Enum):
    ACTIVE = "ACTIVE"
    RETURNED = "RETURNED"
    OVERDUE = "OVERDUE"


class Loan(BaseModel):
    id: int
    bookId: int
    userId: int
    borrowedAt: datetime
    dueDate: datetime
    returnedAt: Optional[datetime] = None
    status: LoanStatus = LoanStatus.ACTIVE

class CreateBookRequest(BaseModel):
    isbn: str
    title: str
    author: str
    publisher: Optional[str] = None
    publishedYear: Optional[int] = None

class CreateLoanRequest(BaseModel):
    bookId: int
    userId: int
    dueDate: datetime


class UpdateLoanRequest(BaseModel):
    status: LoanStatus = LoanStatus.RETURNED
