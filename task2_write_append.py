# task2_write_append.py
# Task 2: Take user input, write it to output.txt, append another line, then read final content

def write_text(path="output.txt", text=None):
    # write (overwrite) initial content
    if text is None:
        text = input("Enter text to write to the file: ").rstrip()
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(text + "\n")
        print(f"Data successfully written to {path}.")
    except Exception as e:
        print(f"Error writing to {path}: {e}")

def append_text(path="output.txt", text=None):
    if text is None:
        text = input("Enter additional text to append: ").rstrip()
    try:
        with open(path, "a", encoding="utf-8") as f:
            f.write(text + "\n")
        print("Data successfully appended.")
    except Exception as e:
        print(f"Error appending to {path}: {e}")

def read_file(path="output.txt"):
    try:
        with open(path, "r", encoding="utf-8") as f:
            print("\nFinal content of output.txt:")
            for line in f:
                print(line.rstrip())
    except FileNotFoundError:
        print(f"Error: The file '{path}' was not found.")
    except Exception as e:
        print(f"Error reading {path}: {e}")

def main():
    write_text()
    append_text()
    read_file()

if __name__ == "__main__":
    main()
