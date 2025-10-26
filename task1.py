"""

LEARNING OBJECTIVES:
- Practice CRUD operations with REST APIs
- Implement filtering and searching
- Handle query parameters for sorting and pagination
- Generate summaries and reports
- Work with enumerations and validation

PROJECT OVERVIEW:
Build a REST API to manage a library of books with categories, authors, and reporting features.

INSTRUCTIONS:
Complete the TODO sections below to build a fully functional Book Library AP
Note: Containerize your App
"""

""" Model"""
from enum import Enum
from pydantic import BaseModel
from datetime import date
from typing import List, Optional, Dict

class BookCategory(str, Enum):
    """Enum for book categories"""
    FICTION = "fiction"
    NONFICTION = "nonfiction"
    SCIENCE = "science"
    HISTORY = "history"
    BIOGRAPHY = "biography"
    TECHNOLOGY = "technology"
    OTHER = "other"

#next_id = 1
class BookCreate(BaseModel):
    title: str
    author: str
    category: BookCategory
    published_date: date

class Book(BookCreate):
    id: int

class AuthorSummary(BaseModel):
    author: str
    book_count: int


class CategorySummary(BaseModel):
    category: str
    book_count: int


""" Databasemodel"""

from typing import List, Optional

class Database:
    """In-memory database template for books"""

    def __init__(self):
        self._books: List[Book] = []
        self._current_id = 1

    def generate_id(self) -> int:
        """Generate next book ID"""
        id = self._current_id
        self._current_id += 1
        return id
        # TODO: Implement ID generation
        

    def add_book(self, book: BookCreate) -> Book:
        """Add a new book to the database"""
        new_book = Book(
        id = self.generate_id(),
        title = book.title,
        author = book.author,
        category = book.category,
        published_date = book.published_date

    )
        self._books.append(new_book)
        return new_book
        #generate_id()
        # TODO: Implement adding a book
        

    def get_all_books(self) -> List[Book]:
        """Return all books"""
        return self._books

        # TODO: Implement retrieving all books
        

    def get_book_by_id(self, book_id: int) -> Optional[Book]:
        """Find a book by ID"""
        for book in self._books:
            if book.id == book_id:
                return book
        # TODO: Implement lookup by ID
        

    def update_book(self, book_id: int, updates: dict) -> Optional[Book]:
        """Update book details by ID"""
        for book in self._books:
            if book.id == book_id:
                if updates.title:
                    book.title = updates.title
                if updates.author:
                    book.author = updates.author
                if updates.category:
                    book.category = updates.category
                print(book)
                return book
        
        # TODO: Implement update

    def delete_book(self, book_id: int) -> bool:
        """Delete a book by ID"""
        for book in self._books:
            if book.id == book_id:
                self._books.remove(book)
                return True
        return False
        # TODO: Implement delete
        

    def get_books_by_category(self, category: BookCategory) -> List[Book]:
        """Retrieve all books in a given category"""
        matching_category = []
        for book in self._books:
            if book.category == category:
                matching_category.append(book)
        return matching_category
    
        # TODO: Implement category filter
        pass

    def get_author_summary(self) -> List[AuthorSummary]:
        """Return count of books per author"""
        summary_dict = {}
        for book in self._books:
            if book.author in summary_dict:
                summary_dict[book.author] += 1
            else:
                summary_dict[book.author] = 1
    
        summary = []
        for author, count in summary_dict.items():
            summary.append(AuthorSummary(author=author, book_count=count))
        return summary
        # TODO: Implement author summary
        

    def get_category_summary(self) -> List[CategorySummary]:
        """Return count of books per category"""
        summary_dict = {}
        for book in self._books:
            if book.category in summary_dict:
                summary_dict[book.category] += 1
            else:
                summary_dict[book.category] = 1

        cat_summary = []
        for category, count in summary_dict.items():
            cat_summary.append(CategorySummary(category=category, book_count=count))
        return cat_summary
        # TODO: Implement category summary
        



"""
API ENDPOINT
"""

from fastapi import FastAPI, HTTPException, status
from typing import List, Optional

app = FastAPI(title="Book Library API")

db = Database()  # in-memory database instance

@app.post("/books")
def create_book(book: BookCreate):
    """Add a new book"""
    new_book = db.add_book(book)
    #db.generate_id()

    return {
        "success": True,
        "data": new_book,
        "message": "Book added successfully"
    }
    
    # TODO: Call db.add_book and return the new book
    

@app.get("/books")
def list_books(category: Optional[BookCategory] = None) -> List[Book]:
    """List all books or filter by category"""
    if category:
        return db.get_books_by_category(category)
    return db.get_all_books()

    # TODO: Return db.get_all_books or db.get_books_by_category
    

@app.get("/books/{book_id}")
def get_book(book_id: int):
    """Retrieve a book by ID"""
    book = db.get_book_by_id(book_id)
    if not book:
        raise HTTPException(status_code= status.HHTP_404_NOT_FOUND, detail="Book not found")
    return book
    # TODO: Return db.get_book_by_id or raise 404
    

@app.put("/books/{book_id}")
def update_book(book_id: int, updates: BookCreate):
    """Update a book by ID"""
    if book_id:
        updated_book = db.update_book(book_id, updates)
        #print(f"=========== {updated_book}")
        return updated_book
    else:
        raise HTTPException(
                status_code = status.HTTP_404_NOT_FOUND,
                detail = "Book with ID not found"
                )
    # TODO: Call db.update_book and return updated book
    

@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int):
    """Delete a book by ID"""
    if book_id:
        return db.delete_book(book_id)
    else:
        raise HTTPException(
                status_code = status.HTTP_204_NO_CONTENT,
                detail = "Book with ID not found"
                )
    # TODO: Call db.delete_book or raise 404
    

@app.get("/summary/authors")
def author_summary():
    """Return summary of books per author"""
    return db.get_author_summary()
    # TODO: Call db.get_author_summary
    

@app.get("/summary/categories")
def category_summary():
    """Return summary of books per category"""
    return db.get_category_summary()
    # TODO: Call db.get_category_summary
    
