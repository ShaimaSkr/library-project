class Library:
    def __init__(self, name):
        self.name = name
        self.books = []    # Relationship: Library contains many Books
        self.members = []  # Relationship: Library has many Members
    
    def addBook(self, book):
        # Relationship: Add a Book to Library's collection
        self.books.append(book)
        print(f"✅ Book '{book.title}' added to {self.name}")
    
    def registerMember(self, member):
        # Relationship: Add a Member to Library's members list
        self.members.append(member)
        print(f"✅ Member '{member.name}' registered to {self.name}")
    
    def removeBook(self, book):
        # Relationship: Remove a Book from Library's collection
        if book in self.books:
            self.books.remove(book)
            print(f"✅ Book '{book.title}' removed from {self.name}")
            return True
        else:
            print(f"❌ Book '{book.title}' not found in {self.name}")
            return False
    
    def removeMember(self, member):
        # Relationship: Remove a Member from Library's members list
        if member in self.members:
            self.members.remove(member)
            print(f"✅ Member '{member.name}' removed from {self.name}")
            return True
        else:
            print(f"❌ Member '{member.name}' not found in {self.name}")
            return False
    
    def showAvailableBooks(self):
        # Show Books from the Library's collection that are available
        print(f"\n=== Available Books at {self.name} ===")
        available = [book for book in self.books if book.isAvailable]
        if available:
            for book in available:
                book.displayInfo()
        else:
            print("No books available right now.")
    
    def showAllBooks(self):
        # Show all Books in the Library's collection
        print(f"\n=== All Books at {self.name} ===")
        if self.books:
            for book in self.books:
                book.displayInfo()
        else:
            print("No books in the library yet.")
    
    def showAllMembers(self):
        # Show all Members registered to the Library
        print(f"\n=== All Members of {self.name} ===")
        if self.members:
            for member in self.members:
                member.displayInfo()
        else:
            print("No members registered yet.")
    
    def findBookByTitle(self, title):
        # Search for a Book in Library's collection by title
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None
    
    def findMemberById(self, member_id):
        # Search for a Member in Library's members by ID
        for member in self.members:
            if member.id == member_id:
                return member
        return None