import smtplib

my_email = "orjiemeka1997@gmail.com"
password = "qeofbfwmvyyaxgte"

connection = smtplib.SMTP("smtp.gmail.com", port=587)
connection.starttls()
connection.login(user=my_email, password=password)
connection.sendmail(from_addr=my_email, to_addrs="real.zagaza@yahoo.com", msg="Hello")
connection.close()