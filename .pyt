books = [
    {"title": "Python Basics", "author": "Ali", "genre": "programming", "available": True},
    {"title": "AI Future", "author": "Sara", "genre": "technology", "available": True},
    {"title": "Love Story", "author": "Mona", "genre": "romance", "available": True}
]

# عرض الكتب
def show_books():
    print("\nAvailable Books:")
    for book in books:
        print(f"{book['title']} by {book['author']} - {book['genre']} - {'Available' if book['available'] else 'Borrowed'}")

# إضافة كتاب
def add_book():
    title = input("Enter book title: ")
    author = input("Enter author: ")
    genre = input("Enter genre: ")

    books.append({"title": title, "author": author, "genre": genre, "available": True})
    print("Book added successfully!")

# البحث عن كتاب
def search_book():
    name = input("Enter book name: ")
    for book in books:
        if name.lower() in book["title"].lower():
            print("Found:", book)
            return
    print("Book not found!")

# استعارة كتاب
def borrow_book():
    name = input("Enter book name: ")
    for book in books:
        if name.lower() == book["title"].lower():
            if book["available"]:
                book["available"] = False
                print("Book borrowed successfully!")
            else:
                print("Book already borrowed!")
            return
    print("Book not found!")

# AI Recommendation بسيط
def recommend_books():
    genre = input("Enter your favorite genre: ")
    print("\nRecommended Books:")
    found = False
    for book in books:
        if genre.lower() == book["genre"].lower():
            print(book["title"])
            found = True
    if not found:
        print("No recommendations found!")

# المينيو
while True:
    print("\n===== Library System =====")
    print("1. Show Books")
    print("2. Add Book")
    print("3. Search Book")
    print("4. Borrow Book")
    print("5. AI Recommend Books")
    print("6. Exit")

    choice = input("Choose: ")

    if choice == "1":
        show_books()
    elif choice == "2":
        add_book()
    elif choice == "3":
        search_book()
    elif choice == "4":
        borrow_book()
    elif choice == "5":
        recommend_books()
    elif choice == "6":
        print("Goodbye 👋")
        break
    else:
        print("Invalid choice!")