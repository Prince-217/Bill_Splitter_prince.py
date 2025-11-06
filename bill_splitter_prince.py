print()
print('Welcome to Bill Splitter App !!')
print('******************************************************')
print()
fbill = float(input('Enter Your Total Bill Amount (in ₹) :- '))
if fbill <= 0:
    print('Please Enter Valid Amount...!!')
npeople = int(input('Enter Number Of People :- '))
if npeople <= 0:
    print('Please Enter Valid Number Of People...!!')
tiper = int(input('Enter Tip Percentage (0/5/10/15/20) :- '))
print()
print('******************************************************')
print()
print('------------------------------------------------')
tipam = (tiper/100)*fbill
tobill = tipam + fbill
eachbill = tobill/npeople

print('Tip Amount (in ₹) :- ',end='')
print('₹',end='')
print(tipam)
print('Total Bill (With Tip) (in ₹) :- ',end='')
print('₹',end='')
print(tobill)
print('Each Person Should Pay (in ₹) :- ',end='')
print('₹',end='')
print(eachbill)
print('------------------------------------------------')
print()
print()
print('Please Enter 1 To Count Another Bill / Enter 0 To Exit...')
achoice = int(input('Would You Like To Calculate Another Bill ? (1/0) :- '))
if achoice == 1:
    print()
    print('Welcome to Bill Splitter App !!')
    print('******************************************************')
    print()
    fbill = float(input('Enter Your Total Bill Amount (in ₹) :- '))
    if fbill <= 0:
        print('Please Enter Valid Amount...!!')
    npeople = int(input('Enter Number Of People :- '))
    if npeople <= 0:
        print('Please Enter Valid Number Of People...!!')
    tiper = int(input('Enter Tip Percentage (0/5/10/15/20) :- '))
    print()
    print('******************************************************')
    print()
    print('------------------------------------------------')
    tipam = (tiper/100)*fbill
    tobill = tipam + fbill
    eachbill = tobill/npeople

    print('Tip Amount (in ₹) :- ',end='')
    print('₹',end='')
    print(tipam)
    print('Total Bill (With Tip) (in ₹) :- ',end='')
    print('₹',end='')
    print(tobill)   
    print('Each Person Should Pay (in ₹) :- ',end='')
    print('₹',end='')
    print(eachbill)

    print()
    print()
    print('Please Enter 1 To Count Another Bill / Enter 0 To Exit...')
    achoice = int(input('Would You Like To Calculate Another Bill ? (1/0) :- '))
elif achoice == 0:
    print()
    print()
    print('Thank You...!!')
    print()
    print('Have a nice day...!!')
    print()
