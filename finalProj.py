class Library:
    def __init__(self):
        self.catalogue = [
            {'Title': 'Python Crash Course', 'Author': 'Eric Matthes', 'Year': 2024, 'Quantity': 4},
            {'Title': 'Learning Python', 'Author': 'Mark Lutz', 'Year': 2013, 'Quantity': 7,},
            {'Title': 'Head First Python', 'Author': 'Paul Barry', 'Year': 2016, 'Quantity': 2,},
            {'Title': 'Introducing Python', 'Author': 'Bill Lubanovic', 'Year': 2019, 'Quantity': 6,},
            {'Title': 'Let It Happen', 'Author': 'Bill James', 'Year': 2019, 'Quantity': 6,},
            {'Title': 'New Person Same Old Mistakes', 'Author': 'Bill Jerkoff', 'Year': 2019, 'Quantity': 6,},
            {'Title': 'Python Basics', 'Author': 'David Amos', 'Year': 2021, 'Quantity': 3,},
            {'Title': 'Learn Python in 1 day', 'Author': 'Jamie Chan', 'Year': 2017, 'Quantity': 6,},
            {'Title': 'Think Python', 'Author': 'Allen Downey', 'Year': 2016, 'Quantity': 10,},
            {'Title': 'Python for Beginner', 'Author': 'Timothy Needham', 'Year': 2017, 'Quantity': 4,},
            {'Title': 'Let Us C', 'Author': 'Yashayant Kanetkar', 'Year': 2004, 'Quantity': 8,},
            {'Title': 'Out of My Mind', 'Author': 'Sharon M. Draper', 'Year': 2015, 'Quantity': 3,},
            {'Title': 'Death Cloud', 'Author': 'Andrew Lane', 'Year': 2013, 'Quantity': 1,},
            {'Title': 'Death', 'Author': 'Andrew Lane', 'Year': 2013, 'Quantity': 1,},
            {'Title': 'Cloud', 'Author': 'Andrew Lane', 'Year': 2013, 'Quantity': 1,},
            {'Title': 'Mathematics-1', 'Author': 'Dipak Chatterjee', 'Year': 2013, 'Quantity': 1,},
        ]
        self.books_borrowed = {}
    
    def addBooks(self):
        title = input("Enter Title of book: ")
        author = input("Enter Author of book: ")
        year = int(input("Enter Year of Publishing: "))
        quantity = int(input("Enter Number of Quantities: "))

        for book in self.catalogue:
            if book['Title'].lower() == title.lower() and book['Author'].lower() == author.lower() and book['Year'] == year:
                book['Quantity'] += quantity
                print(f"Similar book exists")
                print(f"Added {quantity} more copies of {title}")
                return
        
        self.catalogue.append({'Title': title, 'Author': author, 'Year': year, 'Quantity': quantity})
        print(f"Added book {title} with {quantity} copies")

    def borrowBook(self):
        while True:
            choice = input("Do you want to see all the Books(y/n): ")
            if choice == 'y':
                print("All the Books in the Catalogue\n")
                self.displayAllBooks()
            elif choice == 'n':
                pass
            else:
                print("Invalid Input!!\n")
                continue
            
            print("\nEnter your details")
            customer = input("Enter your Name: ").lower().strip()
            uid = input("Enter your id: ") #To avoid multiple same names
            cusId = customer + uid

            print(f"Your Customer ID: {cusId}")

            if cusId in self.books_borrowed and len(self.books_borrowed[cusId]) >= 3:
                print("You have already borrowed 3 books. Return one before borrowing another.")
                return
            
            title = input("Enter Title of the Book: ").lower().strip()

            flag = False
            for book in self.catalogue:
                if book['Title'].lower() == title:
                    flag = True
                    if book['Quantity'] == 0: 
                        print(f"All copies of the {book['Title']} are currently borrowed")
                        return
                    
                    print("Book details")
                    print(f"Title: {book['Title']}, Author: {book['Author']}, Year: {book['Year']}, Quantity: {book['Quantity']}")

                    choice = input("Are you sure you want this Book (y/n): ")

                    if choice == 'y':
                        if cusId not in self.books_borrowed:
                            self.books_borrowed[cusId] = []
                        
                        if book['Title'] in self.books_borrowed[cusId]:
                            print(f"You have already borrowed '{book['Title']}'. You cannot borrow more than one copy.")
                            return

                        if book['Quantity'] > 0:
                            book['Quantity'] -= 1
                            self.books_borrowed[cusId].append(book['Title'])
                            print(f"You have borrowed {book['Title']} Successfully")
                        else:
                            print(f"All copies of the {book['Title']} are currently borrowed")
                            return
                    elif choice == 'n':
                        print("Borrowing Cancelled")
                    return
            if not flag:
                print(f"Book {title.title()} not found in Catalogue")
    
    def returnBook(self):
        customerId = input("Enter your Customer ID: ")
        if customerId not in self.books_borrowed:
            print("You have not borrowed any books yet!!\n")
            return
        
        title = input("Enter Title of the Book: ").lower().strip()

        flag = False
        borrowedBooks = []
        for books in self.books_borrowed[customerId]:
            borrowedBooks.append(books.lower())
        if title not in borrowedBooks:
            print(f"You have not borrowed {title}")
            return
        
        for book in self.catalogue:
            if book['Title'].lower() == title:
                flag = True
                book['Quantity'] += 1

                for t in self.books_borrowed[customerId]:
                    if t.lower() == title:
                        self.books_borrowed[customerId].remove(t)
                        break

                print(f"You have returned '{book['Title']}' successfully!")
                return

        if not flag:
            print("Book not found in Catalogue!!")
            return

    def displayAllBooks(self):
        if not self.catalogue:
            print("No books in catalogue")
        else:
            for book in self.catalogue:
                print(f"Title: {book['Title']}, Author: {book['Author']}, Year: {book['Year']}, Quantity: {book['Quantity']}")
    
    def searchBook(self):
        shortListed = []

        if not self.catalogue:
            print("No books in Catalogue!")
        elif self.catalogue:
            shortName = input("Enter Title keyword to search: ").lower()
            
            for book in self.catalogue:
                if shortName in book['Title'].lower():
                    shortListed.append(book)
            
            if shortListed:
                print(f"Found {len(shortListed)} {'Books' if len(shortListed) > 1 else 'Book'}")
                for book in shortListed:
                    print(f"Title: {book['Title']}, Author: {book['Author']}, Year: {book['Year']}, Quantity: {book['Quantity']}")
            else:
                print("No Books found with that Title!!")
    

    def showBorrowedBooks(self):
        customerId = input("Enter your Customer ID: ")

        if customerId not in self.books_borrowed:
            print("You have not borrowed any books yet!!\n")
            return
        else:
            print("You have borrowed these Books: ")
            for book in self.books_borrowed[customerId]:
                print(book)
    
    def libraryBorrowedBooks(self):
        if not self.books_borrowed:
            print("No borroweed books yet!!\n")
            return
        else:
            print("The customers have borrowed these Books: ")
            for name, book in self.books_borrowed.items():
                print(f"{name}: {book}\n")

    def findBooksByAuthor(self):
        author = input("Enter Name of Author: ").lower().strip()

        foundBooks = []
        for book in self.catalogue:
            if author in book['Author'].lower().strip():
                foundBooks.append(book)

        if not foundBooks:
            print(f"No books found by the author {author.title()}")
            return

        print(f"\nAll books by {author.title()}:")
        for book in foundBooks:
            print(f"Title: {book['Title']}, Year: {book['Year']}, Quantity: {book['Quantity']}")
        
    def sortByYear(self):
        if not self.catalogue:
            print("No book in catalogue.")
            return
        sort_cata=sorted(self.catalogue,key=lambda x:x['Year'])
       
        print("book sorted by year")
        for book in sort_cata:
          print(f"Title: {book['Title']},Year: {book['Year']}, Quantity: {book['Quantity']}")
        
myLib = Library()
while True:
    print("\n---- LIBRARY MENU ----")
    print("1. Show All Books")
    print("2. Search Book")
    print("3. Add New Books")
    print("4. Borrow Books")
    print("5. Return Book")
    print("6. Show Borrowed Books")
    print("7. Find Books by Author")
    print("8. Show All Borrowed Books")
    print("9. show sorted by year")
    print("10. Exit\n")

    choice = input("Enter your choice(1-10): ")

    if choice == '1':
        myLib.displayAllBooks()
    elif choice == '2':
        myLib.searchBook()
    elif choice == '3':
        myLib.addBooks()
    elif choice == '4':
        myLib.borrowBook()
    elif choice == '5':
        myLib.returnBook()
    elif choice == '6':
        myLib.showBorrowedBooks()
    elif choice == '7':
        myLib.findBooksByAuthor()
    elif choice == '8':
        myLib.libraryBorrowedBooks()
    elif choice =='9':
        myLib.sortByYear()
    elif choice == '10':
        print("Exiting Library!!")
        break
    else:
        print("Invalid Choice.. TRY AGAIN!!")