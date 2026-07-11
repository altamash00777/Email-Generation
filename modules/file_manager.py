from pathlib import Path

# Folder where emails will be saved
OUTPUT_FOLDER = Path("generated_emails")

#create the folder if it doesn't exist
OUTPUT_FOLDER.mkdir(exist_ok=True)


def get_unique_filename(customer_name):
    """
    Returns a filename that doesn't already exist.
    """

    file_path = OUTPUT_FOLDER / f"{customer_name}.txt"

    counter = 1

    while file_path.exists():
        file_path = OUTPUT_FOLDER / f"{customer_name}_{counter}.txt"
        counter += 1

    return file_path





def save_email(customer_name, email_text):
    """
    Save the generated email without overwriting existing files.
    """

    file_path = get_unique_filename(customer_name)

    with open(file_path, "w", encoding="utf-8") as file:
        file.write(email_text)

    return file_path