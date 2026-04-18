class Book:
    def __init__(self, id, title, author):
        self.id = id
        self.title = title
        self.author = author
        self.isAvailable = True
    
    def displayInfo(self):
        status = "Available" if self.isAvailable else "Borrowed"
        print(f"ID: {self.id} | {self.title} by {self.author} | Status: {status}")
    
    def borrow(self):
        if self.isAvailable:
            self.isAvailable = False
            print(f"✅ {self.title} has been borrowed.")
            return True
        else:
            print(f"❌ {self.title} is already borrowed.")
            return False
    
    def returnBook(self):
        if not self.isAvailable:
            self.isAvailable = True
            print(f"✅ {self.title} has been returned.")
            return True
        else:
            print(f"❌ {self.title} was not borrowed.")
            return False