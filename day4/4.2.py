# Instructions: Read weight in kg and height in metres; calculate BMI = weight/(height**2).
# Expected behaviour / test: 60, 1.70 -> about 20.76

weight= float(input("Enter weight in kgs:"))
height =float(input("Enter height in metres:"))
BMI= float(weight/(height**2))
print(round(BMI,2))