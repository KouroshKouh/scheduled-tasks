##################### Extra Hard Starting Project ######################
import random
import datetime as dt
import pandas as pd
import smtplib

date_today = dt.date.today()
year = date_today.year
month = date_today.month
day = date_today.day
print(year)
print(month)
print(day)
import smtplib
import datetime as dt
import random
my_email = "kouroshkutm@gmail.com"
password = "wfgv bpmq dhwp loih"

with open("quotes.txt") as file:
    quotes=file.readlines()
    ran_quote=(random.choice(quotes))
print(ran_quote)


letter_number = random.randint(1, 3)
def choose_ket():
    with open(f"letter_templates/letter_{letter_number}.txt", "r") as file:
        letter = file.read()
        letter = letter.replace("[NAME]", i[0])
        print("letter:", letter)
        return letter


def fun_send(ran_quote):

    with smtplib.SMTP('smtp.gmail.com',587) as connection:
        connection.starttls()
        connection.login(my_email,password)
        m=choose_ket()
        connection.sendmail(from_addr=my_email,to_addrs= sec_email,msg=f"Subject: Hello World\n\n {m}!!!")
        # connection.quit()
        # connection.close()

def compare(i):
    if i[2] == str(year) and i[3] == str(month) and i[4] == str(day):
        print(f"Today is Birth day of: {i[0]} and her/his email is {i[1]}")
        fun_send(ran_quote)


with open("birthdays.csv") as birthdays:
    Cont_day=birthdays.readlines()
    new_list = [line.strip().split(",") for line in Cont_day]

for i in new_list:
    # for j in i:
    sec_email = i[1]
    compare(i)


# 2. Check if today matches a birthday in the birthdays.csv

# 3. If step 2 is true, pick a random letter from letter templates and replace the [NAME] with the person's actual name from birthdays.csv

# 4. Send the letter generated in step 3 to that person's email address.




