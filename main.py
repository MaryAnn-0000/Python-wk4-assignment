def main():
    # Ask user for the filename
    filename = input("Enter the name of the file you want to read: ")

    try:
        # Try opening the file
        with open(filename, "r") as infile:
            content = infile.read()

        # Modify the content (example: convert to uppercase)
        modified_content = content.upper()

        # Create a new file name
        new_filename = "modified_" + filename

        # Write the modified content to the new file
        with open(new_filename, "w") as outfile:
            outfile.write(modified_content)

        print(f"Modified file has been saved as: {new_filename}")

    except FileNotFoundError:
        print("Error: The file you entered does not exist.")
    except IOError:
        print("Error: The file could not be read or written.")

if __name__ == "__main__":
    main()

