from matplotlib.image import resample
import csv
import os

file_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'customers-1000.csv'))


def read_csv_file():
    data=[]
    try:
        with open(file_path, 'r',newline='',encoding='utf-8') as csvfile:
            reader=csv.DictReader(csvfile)
            for row in reader:
                data.append(row)
        return {"data": data, "cols": list(data[0].keys()) if data else []}
    except FileNotFoundError:
        print(f"File '{file_path}' not found.")
    except Exception as e:
        print(f"An error occurred while reading the CSV file: {e}")
    

if __name__=="__main__":
    data=read_csv_file()
    print(data)