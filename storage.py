import json
import os

DB_FILE = "books.json"

def load_books() -> list:
    if not os.path.exists(DB_FILE):
        return []
    try:
        with open(DB_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

def save_books(books: list) -> None:
    with open(DB_FILE, "w", encoding="utf-8") as f:
        json.dump(books, f, ensure_ascii=False, indent=4)

def add_book(book_dict: dict) -> bool:
    books = load_books()
    
    # [РЕШЕНИЕ ISSUE #1] Валидация дубликатов по автору и названию
    for book in books:
        if (book["author"].lower() == book_dict["author"].lower() and 
            book["title"].lower() == book_dict["title"].lower()):
            print(f"\\n[Ошибка] Книга '{book_dict['title']}' автора '{book_dict['author']}' уже есть в трекере!")
            return False
            
    books.append(book_dict)
    save_books(books)
    return True

def delete_book(title: str) -> bool:
    books = load_books()
    initial_len = len(books)
    books = [b for b in books if b["title"].lower() != title.lower()]
    save_books(books)
    return len(books) < initial_len
