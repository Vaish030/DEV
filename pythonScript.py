
# a = int (input('enter your score' )) 
# if a >= 90:
#     print ('A')
# elif a <90 and a>=80:
#     print ('B')
# elif a <80 and a>=70:
#     print ('C')
# elif a <69 and a>=60:
#     print ('D')
# elif a <60 and a>=0:
#     print ('F')   
# else:
#     print ('please provide a valid number.')



Studentgrades = {
    'vaish': 40,
    'Boris': 00,
    'Prathamesh': 10
}
print ('\n registery \n')

print ('1. addstudent')
print ('2. updatestudent')
print ('3. printallstudent')
print ('4. exit')

a = int (input('enter value choose 1-4'))
if a ==1:
    name = input ('enter the student name')
    if name in Studentgrades:
        print ('Student already exist')
    else:
        grades = int (input('enter grades'))
        Studentgrades [name] = grades
        print ('addition successfull')
elif a == 2:
    name = input ('updatestudentname')
    if name in Studentgrades:
        print ()