print ("-------- Check your BMI --------")

weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in Centimeters: "))

bmi = (weight / ((height / 100) ** 2))

print(f"Your BMI is: {bmi}")

if bmi < 18.5:
    print("You are underweight.")

elif 18.5 <= bmi < 24.9:
    print("You have a normal weight.")

elif 25 <= bmi < 29.9:
    print("You are overweight.")

else:
    print("You are obese.")

print("Thank you for using the BMI calculator!") 