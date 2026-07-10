import pandas as pd
from email_validator import validate_email,EmailNotValidError

"""
validate email use to check if email is valid
if it is in proper email format

emainotvaliderror
if email is invalid then python raises error
"""

def validate_email_address(email):
    """
    Validate a single email address.
    """
    try:
        validate_email(email)
        return True
    except EmailNotValidError:
        return False



def validate_dataframe(df):
    """
    validate all email address in dataframe
    """
    valid_rows=[]
    invalid_rows=[]

    for _, row in df.iterrows():
        email=row["Email"]

        if validate_email_address(email):
         valid_rows.append(row)
        else:
         invalid_rows.append(row)

    valid_df=pd.DataFrame(valid_rows)
    invalid_df=pd.DataFrame(invalid_rows)

    return valid_df,invalid_df


def remove_duplicate_emails(df):
    """
    Remove duplicate email addresses.
    Keeps the first occurrence.
    """
    duplicate_count = df.duplicated(subset=["Email"]).sum()

    unique_df = df.drop_duplicates(
        subset=["Email"],
        keep="first"
    )

    return unique_df, duplicate_count