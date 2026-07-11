import streamlit as st

from modules.csv_loader import load_csv, validate_columns
from modules.validator import (
    validate_dataframe,
    remove_duplicate_emails
)
from modules.email_generator import generate_email
from modules.file_manager import save_email

# -------------------------------
# Page Configuration
# -------------------------------

st.set_page_config(
    page_title="AI Email Campaign Agent",
    page_icon="📧",
    layout="wide"
)

st.title("📧 AI Email Campaign Automation Agent")
st.write("Upload your customer CSV to begin.")

# -------------------------------
# File Upload
# -------------------------------

uploaded_file = st.file_uploader(
    "Upload Customer CSV",
    type=["csv"]
)

# -------------------------------
# Process Uploaded File
# -------------------------------

if uploaded_file is not None:

    try:
        # Read CSV
        df = load_csv(uploaded_file)

        # Check if CSV is empty
        if df.empty:
            st.error("The uploaded CSV is empty.")
            st.stop()

        # Validate required columns
        columns_valid, missing = validate_columns(df)

        if not columns_valid:
            st.error(f"Missing Columns: {', '.join(missing)}")
            st.stop()

        # Validate email addresses
        valid_df, invalid_df = validate_dataframe(df)

        # Remove duplicate emails
        valid_df, duplicate_count = remove_duplicate_emails(valid_df)

        # Success message
        st.success(f"CSV Uploaded Successfully! ({uploaded_file.name})")

        # -------------------------------
        # Dashboard Metrics
        # -------------------------------

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            st.metric("Total Customers", len(df))

        with col2:
            st.metric("Valid Emails", len(valid_df))

        with col3:
            st.metric("Invalid Emails", len(invalid_df))

        with col4:
            st.metric("Duplicate Emails", duplicate_count)

        st.divider()

        # -------------------------------
        # Original Uploaded Data
        # -------------------------------

        st.subheader("📄 Uploaded Customer Data")
        st.dataframe(df, use_container_width=True)

        st.divider()

        # -------------------------------
        # Valid Email Addresses
        # -------------------------------

        st.subheader("✅ Valid Email Addresses")
        st.dataframe(valid_df, use_container_width=True)

        # -------------------------------
        # Invalid Email Addresses
        # -------------------------------

        if not invalid_df.empty:
            st.subheader("❌ Invalid Email Addresses")
            st.dataframe(invalid_df, use_container_width=True)
        else:
            st.success("🎉 All email addresses are valid!")

        # -------------------------------
        # AI Generated Email Drafts
        # -------------------------------

        st.divider()
        st.subheader("🤖 AI Generated Email Drafts")

        # if st.button("🚀 Generate AI Emails"):

        #     progress_bar = st.progress(0)
        #     status_text = st.empty()

        #     total_customers = len(valid_df)

        #     for index, (_, customer) in enumerate(valid_df.iterrows()):

        #         status_text.write(
        #             f"Generating email {index + 1} of {total_customers} for {customer['name']}..."
        #         )

        #         email = generate_email(
        #             customer["name"],
        #             customer["interest"]
        #         )

        #         # Save email as txt
        #         save_path = save_email(
        #             customer["name"],
        #             email
        #         )

        #         with st.expander(f"📧 {customer['name']}"):
        #             st.write(email)
        #             st.success(f"Saved as: {save_path.name}")

        #         progress_bar.progress((index + 1) / total_customers)

        #     status_text.success("✅ All emails generated successfully!")

        if st.button("🚀 Generate AI Emails"):

            progress_bar = st.progress(0)
            status_text = st.empty()

            total_customers = len(valid_df)

            for index, (_, customer) in enumerate(valid_df.iterrows()):

                status_text.write(
                    f"Processing {index + 1} of {total_customers}: {customer['name']}"
                )

                email = generate_email(
                    customer["name"],
                    customer["interest"]
                )

                save_path = save_email(
                    customer["name"],
                    email
                )

                with st.expander(f"📧 {customer['name']}"):
                    st.write(email)
                    st.success(f"Saved: {save_path.name}")

                progress_bar.progress((index + 1) / total_customers)

            status_text.success("✅ All emails generated successfully!")

    except Exception as e:
        st.error(f"Error: {e}")