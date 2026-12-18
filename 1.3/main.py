from db import fetch_data_from_db,insert_data_into_db

def main():
    if insert_data_into_db():
        data = fetch_data_from_db()
        if data:
            print("Data fetched successfully!")
            for row in data:
                print(row)
        else:
            print("No data found or an error occurred.")
        
if __name__ == "__main__":
    main()