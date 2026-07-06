print("Welcome to the Interactive Personal Data Collector!")

name = input("Please Enter Your Name:")
age = int(input ("Please Enter Your Age:"))
height =float(input("Please Enter Your Height in Meters:"))
fav_num = input ("Please Enter Your Favourite Number:")

print("\nThank You ! Here is the information we collected :\n")

print ("Name :", name, "(Type:" , type(name), "," , "Memory Address:" , id(name) , ")")
print ("Age :", age, "(Type:" , type(age), "," , "Memory Address:" , id(age) , ")")
print ("Height :",height, "(Type:" , type(height), "," , "Memory Address:" , id(height) , ")")
print ("Favourite Number :", fav_num, "(Type:" , type(fav_num), "," , "Memory Address:" , id(fav_num) , ")")

birth_year = 2026 - age
print("\nYour bith year is approximately : " , birth_year, "(based on your age of \n" , age)

rounded_height = int(height)
print("\nYour rounded height is : " , rounded_height)

print ("\nThank you for using the personal data collecter . Good Bye !\n")
