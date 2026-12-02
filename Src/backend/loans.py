import json
from datetime import datetime, timezone
from fastapi import APIRouter, HTTPException
from models import Loan, CreateLoanRequest
from models import UpdateLoanRequest



router = APIRouter(prefix="/loans", tags=["Loans"])

FILE = "04-01_library_testdata_v2.json"


@router.post("/", response_model=Loan, status_code=201)
def create_loans(request: CreateLoanRequest):
    with open(FILE, "r", encoding="utf-8") as file:
        data = json.load(file)
    new_loan = {
        "id": len(data["loans"]),
        "bookId": request.bookId,
        "userId": request.userId,
        "borrowedAt": "2026-12-01T10:00:00",
        "dueDate": str(request.dueDate),
        "returnedAt": None,
        "status": "ACTIVE"
    }

    data["loans"].append(new_loan)
    with open(FILE, "w", encoding="utf-8") as file:
        json.dump(data, file)
    return new_loan

@router.patch("/{loan_id}", response_model=Loan)
def return_book(loan_id: int, request: UpdateLoanRequest):
    with open(FILE, "r", encoding="utf-8") as file:
        data = json.load(file)
    for loan in data["loans"]:
        if loan["id"] == loan_id:

            loan["status"] = "RETURNED"
            loan["returnedAt"] = str(datetime.now())

            for book in data["books"]:
                if book["id"] == loan["bookId"]:
                    book["isAvailable"] = True

                with open(FILE, "w", encoding="utf-8") as file:
                    json.dump(data, file)
                return loan

            raise HTTPException(status_code=404, detail="Loan not found")
