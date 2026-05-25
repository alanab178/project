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
