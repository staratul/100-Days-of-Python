import smtplib
import datetime as dt
import random

MY_EMAIL = ""
MY_PASSWORD = ""

now = dt.datetime.now()
weekday = now.weekday()
if weekday == 0:
    with open("quotes.txt") as quote_file:
        all_quotes = quote_file.readlines()
        quote = random.choice(all_quotes)

    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(MY_EMAIL, MY_PASSWORD)
        connection.sendmail(
            from_addr=MY_EMAIL,
            to_addrs="atulji.star@gmail.com",
            msg=f"Subject:Monday Motivation\n\n{quote}"
        )





# import smtplib
#
# my_email = ""
# password = ""
#
# connection = smtplib.SMTP("smtp.gmail.com")
# connection.starttls()
# connection.login(user=my_email, password=password)
# connection.sendmail(from_addr=my_email, to_addrs="atul@gmail.com", msg="Subject:Hello\n\nThis is body of my mail")
# connection.close()


# import datetime as dt
#
# now = dt.datetime.now()
# print(now)