# Question 1: Read and Write files

def read_and_write_file(input_file, output_file):
    try:
        # Open the input file in read mode
        with open(input_file, "r", encoding="utf-8") as infile:
            content = infile.read()

        # Modify the content example make text uppercase)
        modified_content = content.upper()

        # Write to the output file
        with open(output_file, "w", encoding="utf-8") as outfile:
            outfile.write(modified_content)

        print(f"File '{input_file}' was read successfully and modified content saved to '{output_file}'.")

    except FileNotFoundError:
        print(f"Error: The file '{input_file}' does not exist.")
    except IOError:
        print(f"Error: Could not read or write the file.")

# Question 2: Error handling

def read_file_with_error_handling():
    filename = input("Enter the filename to read: ")

    try:
        with open(filename, "r", encoding="utf-8") as file:
            print("\nFile content:")
            print(file.read())
    except FileNotFoundError:
        print(f"Error: The file '{filename}' does not exist.")
    except PermissionError:
        print(f"Error: You don't have permission to read '{filename}'.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Execution of the functions
read_and_write_file("input.txt", "output.txt")
read_file_with_error_handling()

