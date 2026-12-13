from datetime import datetime
DOB=input("Enter your Date of Birth :")
dob=datetime.strptime(DOB, "%d-%m-%Y")
Today=datetime.today()
age=Today.year-dob.year-((Today.month, Today.day)<(dob.month, dob.day))
print(f"Your Age is {age}")