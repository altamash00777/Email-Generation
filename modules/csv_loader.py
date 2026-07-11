import pandas as pd

def load_csv(upload_file):
    """
    Read the uploaded csv file and return a cleaned DataFrame.
    """

    df = pd.read_csv(upload_file)

    # Remove extra spaces from column names
    df.columns = df.columns.str.strip()

    # Convert column names to lowercase
    df.columns = df.columns.str.lower()

    return df  
  


REQUIRED_COLUMNS = ["name", "email", "interest"]

def validate_columns(df):
    """
    Checks whether the uploaded CSV contains all required columns.
    """
    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]

    if missing:
        return False, missing

    return True, []

def preview_data(df):
    """
    returns the DataFrame for preview
    """

    return df


