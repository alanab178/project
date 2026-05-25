

    # --- models.py ---
"models.py"
class Book:
    def __init__(self, author: str, title: str, rating: int, read_date: str):
        self.author = author.strip()
        self.title = title.strip()
        self.rating = int(rating)
        self.read_date = read_date.strip()

    def to_dict(self) -> dict:
        return {
            "author": self.author,
            "title": self.title,
            "rating": self.rating,
            "read_date": self.read_date
        }
""",

    # --- storage.py ---
    "storage.py": """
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
""",

    # --- stats.py ---
    "stats.py": """
from storage import load_books

def get_average_rating() -> float:
    books = load_books()
    if not books:
        return 0.0
    total = sum(b["rating"] for b in books)
    return round(total / len(books), 2)

def get_stats_by_authors() -> dict:
    books = load_books()
    stats = {}
    for b in books:
        author = b["author"]
        if author not in stats:
            stats[author] = []
        stats[author].append(b["title"])
    return stats
""",

    # --- main.py ---
    "main.py": """
import sys
from models import Book
import storage
import stats

def main():
    while True:
        print("\\n" + "="*35)
        print(" ТРЕКЕР ПРОЧИТАННЫХ КНИГ ")
        print("="*35)
        print("1. Добавить книгу")
        print("2. Показать все книги")
        print("3. Показать среднюю оценку")
        print("4. Статистика по авторам")
        print("5. Удалить книгу")
        print("6. Выход")
        print("="*35)
        
        choice = input("Выберите действие (1-6): ").strip()
        
        if choice == "1":
            author = input("Введите автора книги: ").strip()
            title = input("Введите название книги: ").strip()
            
            # Валидация оценки от 1 до 5
            while True:
                try:
                    rating = int(input("Введите оценку (целое число от 1 до 5): "))
                    if 1 <= rating <= 5:
                        break
                    print("Некорректная оценка. Введите число от 1 до 5.")
                except ValueError:
                    print("Ошибка! Введите целое число.")
                    
            read_date = input("Введите дату прочтения (ГГГГ-ММ-ДД): ").strip()
            
            new_book = Book(author, title, rating, read_date)
            if storage.add_book(new_book.to_dict()):
                print(f"✓ Книга '{title}' успешно добавлена в список!")
                
        elif choice == "2":
            books = storage.load_books()
            if not books:
                print("\\nУ вас пока нет прочитанных книг.")
            else:
                print("\\n--- ПРОЧИТАННЫЕ КНИГИ ---")
                for i, b in enumerate(books, 1):
                    print(f"{i}. '{b['title']}' — {b['author']} | Оценка: {b['rating']} | Дата: {b['read_date']}")
                    
        elif choice == "3":
            avg = stats.get_average_rating()
            print(f"\\nСредняя оценка ваших прочитанных книг: {avg} из 5")
            
        elif choice == "4":
            author_data = stats.get_stats_by_authors()
            if not author_data:
                print("\\nБаза данных пуста.")
            else:
                print("\\n--- СТАТИСТИКА ПО АВТОРАМ ---")
                for author, titles in author_data.items():
                    print(f"• {author}: {', '.join([f'«{t}»' for t in titles])} (Всего: {len(titles)})")
                    
        elif choice == "5":
            title = input("Введите точное название книги для удаления: ").strip()
            if storage.delete_book(title):
                print(f"✓ Книга '{title}' успешно удалена из трекера!")
            else:
                print(f"✕ Книга с названием '{title}' не найдена.")
                
        elif choice == "6":
            print("\\nВыход из программы. Приятного чтения!")
            sys.exit(0)
        else:
            print("\\nОшибка: неверный пункт меню. Повторите попытку.")

if __name__ == "__main__":
    main()
