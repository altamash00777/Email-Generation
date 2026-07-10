import pandas as pd

def load_csv(upload_file):
    """
    Read the uploaded csv file and returns a DataFrame
    """
  
    return pd.read_csv(upload_file)
  
  


REQUIRED_COLUMNS = ["Name", "Email", "Interest"]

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


