from models import Book, Member, Library

def main():
    print("=" * 55)
    print("📖 LIBRARY MANAGEMENT SYSTEM - WITH RELATIONSHIPS")
    print("=" * 55)
    
    # Create Library (1 Library)
    myLibrary = Library("City Central Library")
    print(f"\n📚 Created: {myLibrary.name}")
    
    # Create Books (many Books)
    print("\n--- Creating Books ---")
    book1 = Book(1, "The Great Gatsby", "F. Scott Fitzgerald")
    book2 = Book(2, "1984", "George Orwell")
    book3 = Book(3, "To Kill a Mockingbird", "Harper Lee")
    
    # RELATIONSHIP: Library contains many Books
    print("\n--- Adding Books to Library ---")
    myLibrary.addBook(book1)  # Library -- contains --> Book
    myLibrary.addBook(book2)  # Library -- contains --> Book
    myLibrary.addBook(book3)  # Library -- contains --> Book
    
    # Create Members (many Members)
    print("\n--- Creating Members ---")
    member1 = Member(101, "Alice Johnson", "alice@email.com")
    member2 = Member(102, "Bob Smith", "bob@email.com")
    
    # RELATIONSHIP: Library has many Members
    print("\n--- Registering Members to Library ---")
    myLibrary.registerMember(member1)  # Library -- has --> Member
    myLibrary.registerMember(member2)  # Library -- has --> Member
    
    # Show all Books in Library
    myLibrary.showAllBooks()
    
    # Show all Members of Library
    myLibrary.showAllMembers()
    
    # RELATIONSHIP: Member borrows many Books
    print("\n" + "=" * 40)
    print("--- BORROWING BOOKS ---")
    print("=" * 40)
    member1.borrowBook(book1)  # Member -- borrows --> Book
    member2.borrowBook(book2)  # Member -- borrows --> Book
    member2.borrowBook(book3)  # Member -- borrows --> Book
    
    # Show available books after borrowing
    myLibrary.showAvailableBooks()
    
    # Show member info (shows their borrowed books)
    member1.displayInfo()
    member2.displayInfo()
    
    # RELATIONSHIP: Member returns a Book
    print("\n" + "=" * 40)
    print("--- RETURNING BOOKS ---")
    print("=" * 40)
    member1.returnBook(book1)  # Member returns Book
    
    # Show available books again
    myLibrary.showAvailableBooks()
    
    # Show updated member info
    member1.displayInfo()
    
    # Demonstrate searching in Library
    print("\n" + "=" * 40)
    print("--- SEARCHING IN LIBRARY ---")
    print("=" * 40)
    found_book = myLibrary.findBookByTitle("1984")
    if found_book:
        print(f"✅ Found: {found_book.title} by {found_book.author}")
    
    found_member = myLibrary.findMemberById(102)
    if found_member:
        print(f"✅ Found member: {found_member.name}")
    
    # Demonstrate removing from Library
    print("\n" + "=" * 40)
    print("--- RELATIONSHIP SUMMARY ---")
    print("=" * 40)
    print(f"📚 Library '{myLibrary.name}' contains:")
    print(f"   - {len(myLibrary.books)} books")
    print(f"   - {len(myLibrary.members)} members")
    print(f"\n👥 Members and their borrowed books:")
    for member in myLibrary.members:
        print(f"   - {member.name}: {len(member.borrowedBooks)} books borrowed")
    
    print("\n" + "=" * 55)
    print("✅ Library Management System Demo Complete!")
    print("=" * 55)

if __name__ == "__main__":
    main()