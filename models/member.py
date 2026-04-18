class Member:
    def __init__(self, id, name, email):
        self.id = id
        self.name = name
        self.email = email
        self.borrowedBooks = []  # Relationship: Member borrows many Books
    
    def borrowBook(self, book):
        # Relationship: Member can borrow a Book
        if len(self.borrowedBooks) >= 3:
            print(f"❌ {self.name} cannot borrow more than 3 books.")
            return False
        
        if book.borrow():
            self.borrowedBooks.append(book)
            print(f"📚 {self.name} borrowed '{book.title}'")
            return True
        return False
    
    def returnBook(self, book):
        # Relationship: Member returns a Book
        if book in self.borrowedBooks:
            book.returnBook()
            self.borrowedBooks.remove(book)
            print(f"📚 {self.name} returned '{book.title}'")
            return True
        else:
            print(f"❌ {self.name} didn't borrow '{book.title}'")
            return False
    
    def displayInfo(self):
        print(f"\n=== Member: {self.name} ===")
        print(f"ID: {self.id} | Email: {self.email}")
        print(f"Borrowed books ({len(self.borrowedBooks)}/3):")
        if self.borrowedBooks:
            for book in self.borrowedBooks:
                print(f"  - {book.title}")
        else:
            print("  No books borrowed")