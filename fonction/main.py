def greet(name):
    print('Hi how are you '+name)

#greet('alyia ?')
#greet('daniela')

def maths(length,height):
    answer=length*height
    print(answer)

maths(5,5)
maths(6,8)

def even(num):
    if num%2==0:
        print('Those numbers are even')
    else:
        print('This numbers are not even')

even(67)

def divide(num1,num2):
    answer1=num1/num2
    print(answer1)

divide(32,4)

def divide(num1,num2):
    return num1/num2
answer2=divide(20,10)
print(answer2)

def area(length,base):
    return (length*base)/2
area1=area(10,78)
print(area1)


def area(side):
    answer=side*side
    print(answer)
area(5)
area(20)

def area():
    answer=5*5
    print(answer)

area()
area()