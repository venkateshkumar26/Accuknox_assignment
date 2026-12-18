from db import create_table, insert_data, get_books,  attr

if __name__ == "__main__":
    create_table()
    insert_data()
    books = get_books()
    for book in books:
        for col in attr:
            print(f"{col}: {book[attr.index(col)]}")
        print("--------------------")