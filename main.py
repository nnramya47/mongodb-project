from book_operation import *
def menu():
    print("\n--- Library Book Management CLI ---")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Update Book")
    print("5. Delete Book")
    print("6. Summary Report")
    print("0. Exit")

while True:
    menu()
    choice = int(input("Enter your choice:"))
    if choice == 1:
        add_book()
    elif choice == 2:
        view_books()
    elif choice == 3:
        search_book()
    elif choice == 4:
        update_book()
    elif choice == 5:
        delete_book()
    elif choice == 6:
        #summary report
        pass
    elif choice == 0:
        print("Goodbye!")
        break