
def convert1(meter):
    return (meter*3.28084)

def convert2(centimeter):
    return(centimeter/2.54)

def convert3(kilometer):
    return(kilometer/1,609)

while True:


    print('Welcome to the unit conversion app \n')
    print('What would you like to convert:\n1. meters to feet\n2.centimeters to inches\n3.kilometers to miles\n4.exit')
    choice=input('Choose your option:')

    if choice=='1':
        value1=int(input('How many meters:'))
        answer1=convert1(value1)
        print(answer1)

    elif choice=='2':
        value2=int(input('How many centimeters:'))
        answer2=convert2(value2)
        print(answer2)

    elif choice=='3':
        value3=int(input('How many kilometres:'))
        answer3=convert3(value3)
        print(answer3)

    elif choice=='4':
        print('Goodbye, thanks for using the app!')
        break