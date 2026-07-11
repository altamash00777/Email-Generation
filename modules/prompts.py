def build_email_prompt(name, interest):
    return f"""
You are an expert email marketing copywriter.

Write a professional and engaging marketing email.

Customer Details:
- Name: {name}
- Interest: {interest}

Instructions:
1. Create an attractive subject line.
2. Start with "Hello {name},".
3. Personalize the email based on the customer's interest.
4. Keep the tone friendly and professional.
5. Keep the email between 120 and 180 words.
6. End with a strong call to action.
7. Sign off with:
   Best Regards,
   AI Email Campaign Team

Return only the email.
"""