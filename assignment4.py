def read_modify_write_file(input_filename, output_filename):
    try:

        with open(input_filename, 'r') as file_to_read:
            with open(output_filename, 'w') as file_to_write:
                print(f"Files '{input_filename}' and '{output_filename}' are open.")

                lines_processed = 0
                for line in file_to_read:
                    modified_line = line.upper()

                    file_to_write.write(modified_line)
                    lines_processed += 1

                print(f"Finished processing! {lines_processed} lines were read, made uppercase, and written.")

        print(f"Success! All modified content has been saved to '{output_filename}'.")

    except FileNotFoundError:
        # This error happens if Python can't find the 'input_filename'.
        print(f"\nOh no! Error: The file '{input_filename}' doesn't seem to exist. "
              "Please double-check the file's name and its location (path).")
    except PermissionError:
        # This error happens if your program isn't allowed to read the input file
        # or create/write to the output file.
        print(f"\nAccess Denied! Error: You don't have the necessary permissions "
              f"to read '{input_filename}' or write to '{output_filename}'. "
              "Check your file security settings.")
    except IOError as e:
        # This catches other general input/output errors (e.g., disk full).
        print(f"\nAn unexpected file problem happened: {e}. "
              "Something went wrong while trying to access the files.")
    except Exception as e:
        # This is a 'catch-all' for any other unexpected errors.
        print(f"\nAn unhandled error occurred: {e}. "
              "Something completely unexpected happened during the process.")

