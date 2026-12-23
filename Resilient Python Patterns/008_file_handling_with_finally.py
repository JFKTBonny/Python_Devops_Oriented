# Script: 008_file_handling_with_finally.py

if __name__ == "__main__":
    # Open the file before the try block: if opening fails, there is nothing to close
    file = open('data.txt', 'r')
    try:
        data = file.read()
    finally:
        # Ensure the file is closed regardless of success or failure
        file.close()

    # Process or print the data (optional)
    print(data)
