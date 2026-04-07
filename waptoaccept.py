phy = int(input("Enter the value of phy:"))
chem = int(input("Enter the value of chem:"))
math = int(input("Enter the value of math:"))

gender = input("Enter your gender (male/female): ")

total = phy + chem + math
print("Total Marks" ,total)

percentage = percentage = total / 3.0
print("Total Percentage", percentage)

if percentage >= 60 and gender == "male":
    print("Eligible for data entry job")
else:
  print("Not eligible")