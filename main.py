def file_read_write():
    try:
        # input filename
        input_file = input("Enter the name of the file to read: ")

        # Open and read the file
        with open(input_file, "r") as f:
            content = f.read()

        # Modify the content (example: make it uppercase)
        modified_content = content.upper()

        #  new filename
        output_file = input("Enter the name of the new file to save modified content: ")

        # Write modified content to the new file
        with open(output_file, "w") as f:
            f.write(modified_content)

        print(f"Modified content written successfully to '{output_file}'.")

    except FileNotFoundError:
        print("Error: The file you entered does not exist.")
    except PermissionError:
        print("Error: You don’t have permission to read/write this file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


# Run program
file_read_write()
