# python ->
# def -> 

def hello():
    print("helllo world")

    # function
    hello() # calling the function
    hello() # calling the function
    hello() # calling the function
    hello() # calling the function
 # function -> parameters,argruments
 #
def printName(name):
    print("Rahul")
    print("Ram")
    print("hari")


# return statement
def add(a,b):
    return a+b
print(add(2,2))


def getinfo():
    return f"hellow world"
print(getinfo())
# function types return and non return statement
# 1. no parameters , no return -> hello()
# 2. paramerters , no return -> printName(name)
# 3. 

# parameers in python fun
# 1.default parameter

def defaultParamete(a=0, b=30):
    print(a+b)


    defaultParamete( )
    defaultParamete(10)
    defaultParamete(30,20)



   # wap to print the power of two numbers using default parameters
def power(a=2, b=3):
    print(a ** b)

power()         # Uses default values: 2^3
power(5)        # Uses a=5, b=3: 5^3
power(2, 4)     # Uses a=2, b=4: 2^4


# positional parameter
def normalFun(name,ge):
     print (f"my name is {age} and age is {name}")
     normalFun("shishir,25")   


# 2. keyword parameter
def myfun(name, age):
    print(f"My name is {name} and my age is {age}")

myfun(name="shishir", age=25)
myfun(age=30, name="rahul")



    
# 3. args parameter
def printNames(*names):
    for name in names:
        print(name)

printNames("shishir", "rahul", "ram")



# 4 ** kwargs parameter
def abc(*args,  **kwargs):
    print(args)
    print(kwargs)

abc("kathmandu", "butwal", "palpa", name="shishir", age=27)





# wap to use all the parametr types in a single function

def allParameters(a, b=10, *args, **kwargs):
    print(f" a: {a}")
    print(f"b: {b}")
    print (f"args: {args}")
    print(f"kwarg: {kwargs}")
allParameters(5)
allParameters(5,20, "hellow","world", name="shishir",  age=25)


allParameters(10,20,30,40, name ="hari", age=25, gender = "male")




#def -> lambda function -> anonymous function()
x = lambda :25
print(x())
adds = lambda a,b: a+b
print(adds(100,20))




abcs = int(input("enter a number"))
even = lambda x: "even"if x % 2 == 0 else "odd"
print (even(abcs))










# recursion -> function calling itself
def rec(n):
    if n == 0:
        return 0
    else:

      return n + rec(n-1)            
    # 996
    print(rec(100))                 
