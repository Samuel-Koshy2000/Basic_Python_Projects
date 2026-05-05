#Tip Calculator

print("Welcome to the tip calculator!")
bill = float(input("What was the total bill ? $"))

tip = float(input("How much tip would you like to give ? 10,12,15 ?"))


#Calc. the percentage of the tip

new_Tip = (tip / 100) * bill

print("How many people to split the bill ? ")

people = int(input("Enter the number of people you want to split between : "))

#Updated Bill
new_Bill =  (new_Tip+bill)/people

#Using F string to place the float
print(f"Your individual bill is : {new_Bill}")
