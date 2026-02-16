def calculate_bmi(weight_kg,height_cm):
    # Convert height from cm to meters
    height_m = height_cm/100

    #Avoid division by zero
    if height_m == 0:
        print("Height cannot be zero.")
        return

    #Calculate BMI
    bmi = weight_kg / (height_m ** 2)

    #Determine BMI Category
    if bmi < 18.5: 
        category = "Underweight"
    elif bmi < 25:
        category = "Normal"
    elif bmi < 30:
        category = "Overweight"
    else: 
        category = "Obese"

    #Format Output
    weight_text = f"{weight_kg:.1f}kg"
    height_text = f"{round(height_cm)}cm"
    bmi_text = f"BMI={bmi:.1f}"

    #display output
    print(f"Weight:{weight_text}")
    print(f"Height:{height_text}")
    print(bmi_text)
    print(f"Category:{category}")

    #Example usage
try: 
    weight = float(input("Enter weight in kg:"))
    height = float(input("Enter height in cm:"))


    calculate_bmi(weight,height)#calls the function and passes variables

except ValueError:
    print("Please enter valid numeric inputs.")

