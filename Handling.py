def modify_content(content):
    """Modify the file content (example: make it uppercase)."""
    return content.upper()

def process_file():
    try:
        input_filename = input("Enter the name of the file to read: ")
        with open(input_filename, "r") as infile:
            content = infile.read()
        
        modified = modify_content(content)
        
        output_filename = "modified_" + input_filename
        with open(output_filename, "w") as outfile:
            outfile.write(modified)
        
        print(f"Modified content written to {output_filename}")
    
    except FileNotFoundError:
        print("Error: The file you entered does not exist.")
    except PermissionError:
        print("Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

process_file()
