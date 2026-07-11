# from concurrent.futures import ThreadPoolExecutor, as_completed


# def generate_email_for_customer(customer):
#     """
#     Generate an email for one customer.
#     """

#     email = generate_email(
#         customer["Name"],
#         customer["Interest"]
#     )

#     return {
#         "name": customer["Name"],
#         "email": customer["Email"],
#         "interest": customer["Interest"],
#         "generated_email": email
#     }


# def generate_all_emails(valid_df, max_workers=5):
#     """
#     Generate emails in parallel.
#     """

#     results = []

#     customers = valid_df.to_dict("records")

#     with ThreadPoolExecutor(max_workers=max_workers) as executor:

#         futures = [
#             executor.submit(generate_email_for_customer, customer)
#             for customer in customers
#         ]

#         for future in as_completed(futures):
#             results.append(future.result())

#     return results