# STEP 1 - schemas: the shape of the data
from pydantic import BaseModel


class BookIn(BaseModel):      # what the client sends
    # TODO: title (text), author (text), year (integer)
    title: str
    author: str
    year: int


class Book(BookIn):           # what the API returns: the same, plus an id
    # TODO: id (integer)
    id: int
