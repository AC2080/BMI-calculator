name = [0]*5
weight = [0]*5
height = [0]*5
BMI = [0]*5
s = 0
c = 0
count = 0
count1 = 0
count2 = 0
count3 = 0
for x in range(5):
    name[x] = input("Enter your name: ")
    weight[x] = int(input("Enter your weight: "))
    height[x] = float(input("Enter your height: "))
    BMI[x] = (weight[x])/(height[x])**2
    print(f"BMI for {name[x]} is {BMI[x]}")
    s+=BMI[x]
    c+=1
avg = s/c
for i in range(5):
    if(BMI[i] > avg):
             print(f"{name[i]}'s BMI is above the average BMI")
    if(BMI[i] < 18.5):
        count+=1
        print(f"{name[i]} is underweight")
    elif(BMI[i] >= 18.5 and BMI[i] <= 24.9):
        count1+=1
        print(f"{name[i]} is healthy")
    elif(BMI[i] > 24.9 and BMI[i] <= 29.9):
        count2+=1
        print(f"{name[i]} is overweight")
    elif(BMI[i] > 29.9):
        count3+=1
        print(f"{name[i]} is obese")
    else:
        print(f"{name[i]} is not in any of the descriptions")
print("About",count, "people are underweight", "\nAbout", count1, "people are healthy" "\nAbout",count2, "people are overweight", "\nAbout",count3,"people are obese")
print(f"the average BMI is {avg}")



        
