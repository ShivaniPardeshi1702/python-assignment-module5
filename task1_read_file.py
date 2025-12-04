# task1_read_file.py
# Task 1: Open and read sample.txt line by line and handle errors gracefully

def read_file(path="sample.txt"):
    try:
        with open(path, "r", encoding="utf-8") as f:
            print("Reading file content:")
            for idx, line in enumerate(f, start=1):
                # rstrip to avoid extra blank lines when printing
                print(f"Line {idx}: {line.rstrip()}")
    except FileNotFoundError:
        print(f"Error: The file '{path}' was not found.")
    except PermissionError:
        print(f"Error: Permission denied when trying to open '{path}'.")
    except Exception as e:
        # Catch-all for unexpected exceptions
        print(f"An unexpected error occurred: {e}")

def main():
    # you can allow the user to provide a filename if desired
    # filename = input("Enter filename to read (press Enter to use sample.txt): ").strip()
    # if filename == "":
    #     filename = "sample.txt"
    filename = "sample.txt"
    read_file(filename)

if __name__ == "__main__":
    main()
