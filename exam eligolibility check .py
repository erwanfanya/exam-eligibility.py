medical_cuase = input("did you have a medical cause yes or no :")
atten = int(input("enter the attedance of the students; "))
if medical_cuase == 'yes':
    print("your allowed")
else:
    if atten >=75:
        print("allowed")
    else:
        print("not allowed")        