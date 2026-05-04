
def calculate_bmi(height, weight):
    print("Height = " + str(height))
    print("Weight = " + str(weight))
    bmi = float(weight/(height*height)) 
    print(round(bmi,1))
# def category(bmi):
    if  bmi< 18.5:
        print("Under weight")
        return -1
    elif bmi >= 18.5 and bmi <= 25.0:
        print("Normal weight")
        return 0
    else:
        print("Overweight")
        return 1


calculate_bmi(weight=69, height=1.50)
# category( calculate_bmi)
print (calculate_bmi())


