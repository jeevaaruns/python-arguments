def greet(name,message='good morning'):
    return f'{message} {name}'

greetings=greet('dhanya')
print(greetings)

def total_amt(cost,tip_per):
    total=cost*(1 + 0.01*tip_per)
    total= round(total,2)
    print('total amount to be paid is $',total)
total_amt(200,20)

def cube(number):
    cube=number*number*number

def by_three(number):
    if number%3==0:
        return cube(number)
    else:
        return False
print(by_three(9))
print(by_three(4))

def factorial(number):
    if number==0 or number==1:
        return 1
    else:
        return number*factorial(number-1)

number=int(input('enter the number : '))
print(factorial(number))
