# STEP 4 - routers: the endpoints. Read the request, call the service, choose the status.
from fastapi import APIRouter, HTTPException

from app.schemas.book import Book, BookIn
from app.services import book_service

router = APIRouter(prefix="/books", tags=["books"])


@router.get("")                       # example, already done
def list_books(author: str | None = None):
    return book_service.list_books(author)


# TODO: GET /books/{book_id}      -> the book, or 404
@router.get("/{book_id}", response_model=Book)
def get_book(book_id: int):
    book = book_service.get_book(book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Livre introuvable")
    return book


# TODO: POST /books               -> 201 and the new book, or 409 if the title exists
@router.post("", status_code=201, response_model=Book)
def add_book(new: BookIn):
    book = book_service.add_book(new)
    if book is None:
        raise HTTPException(status_code=409, detail="Ce titre existe déjà")
    return book


# TODO: DELETE /books/{book_id}   -> 204, or 404
@router.delete("/{book_id}", status_code=204)
def delete_book(book_id: int):
    if not book_service.delete_book(book_id):
        raise HTTPException(status_code=404, detail="Livre introuvable")
