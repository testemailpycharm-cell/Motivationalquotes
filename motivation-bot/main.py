import os
import smtplib
import random
import datetime

# Get credentials from environment variables
EMAIL_ADDRESS = os.environ["EMAIL_ADDRESS"]
EMAIL_PASSWORD = os.environ["EMAIL_PASSWORD"]

# Recipients
emails = {
    "Sondre": "sondreisak@icloud.com",
    "Bastian": "bastianhhb@icloud.com"
}

# Run only on Mondays (weekday 0)
if datetime.datetime.now().weekday() == 0:
    with open("quotes.txt", "r") as file:
        content = file.readlines()
        quote_of_the_day = random.choice(content).strip()

    with smtplib.SMTP("smtp.gmail.com", 587) as connection:
        connection.starttls()
        connection.login(user=EMAIL_ADDRESS, password=EMAIL_PASSWORD)
        for name, recipient in emails.items():
            connection.sendmail(
                from_addr=EMAIL_ADDRESS,
                to_addrs=recipient,
                msg=f"Subject:Motivational Quote for {name}\n\n{quote_of_the_day}"
            )
    print("✅ Emails sent.")
else:
    print("ℹ Not Monday — no email sent.")
