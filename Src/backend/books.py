import json
from fastapi import APIRouter
from models import Book
from fastapi import HTTPException
from models import CreateBookRequest


router = APIRouter(prefix="/books", tags=["Books"])

FILE = "04-01_library_testdata_v2.json"
#@cbv(router)
#class UserAPI(BaseAPI)
#db: Session = Depends(get_db)

@router.get("/", response_model=list[Book])
def get_all_books(q: str | None = None):
    with open(FILE, "r", encoding="utf-8") as file:
        data = json.load(file)
    books = data["books"]

    if q: # Schauen ob der User den Begriff eingegeben hat, wonach der User sucht.
        books = [
            book for book in books
            if q.lower() in book["title"].lower()
            or q.lower() in book["author"].lower()
            or q.lower() in book["isbn"].lower()
        ]
    return books

@router.get("/search")
def search_book(q: str):
    with open(FILE, "r", encoding="utf-8") as file:
        data = json.load(file)
    return [ # Sucht die ganzen Bücher die der User möchte.
        book for book in data["books"]
        if q.lower() in book["title"].lower()
        or q.lower() in book["author"].lower()
    ]

@router.get("/{book_id}", response_model=Book)
def get_book(book_id: int):
    with open(FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    for book in data["books"]:
        if book["id"] == book_id: # schaut, ob die id von einem buch mit der id von dem buch wo der user will gleich ist.
            return book
    raise HTTPException(status_code=404, detail="Book not found")

@router.post("/", response_model=Book, status_code=201)
def create_book(book_request: CreateBookRequest):
    with open(FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    new_id = 0
    for book in data["books"]:
        if book["id"] >= new_id:
            new_id = book["id"] +1

    new_book = {
        "id": new_id,
        "isbn": book_request.isbn,
        "title": book_request.title,
        "author": book_request.author,
        "publisher": book_request.publisher,
        "publishedYear": book_request.publishedYear,
        "isAvailable": True
    }

    data["books"].append(new_book)

    with open(FILE, "w", encoding="utf-8") as file:
        json.dump(data, file)
    return new_book


@router.delete("/{book_id}", status_code=204)
def delete_book(book_id: int):
    with open(FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    books = data["books"]
    for book in books:
        if book["id"] == book_id:
            books.remove(book)
            with open(FILE, "w", encoding="utf-8") as file:
                json.dump(data, file)
            return
    raise HTTPException(status_code=404, detail="Book not found")





