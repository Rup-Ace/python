#operation and operands
print(5+5)
#operand -> 5,5
#operators ->+
print ("add",5+5)
print("sub",5-5)
print ("mul",5*5)
print ("power",5**2)
print ("//",5//5)




#WAP to print the sum of two numbers by asking input from user
print(f"the suum of two numers is {5+5}")

#assignment opertors
# =, +=.
a=10
print(a)
#a = a+ 10
a += 10
print (a)
a *=10
print(a)
a //=5
print(a)
a /=2
print(a)



#comparsion oprators -> boole
# ==, >, <,
print(5==5)
print(5>5)

print(5>5)
print(5>=5)
print(5!=5)
print(5<5)


# logical operators
print (True and False)
print (True or True)
 
#NOT
print(not True)
print (not False)
 

 #OR
print(True or False)
print (True or True)



#Identify Operators

a=20
b="20" 
print (a is b)  
print(a is not b)



# memebership operators
list1 = [ 1,2,3,4,5,6,7,8,9]
print(5 in list1)

print(5 not in list1)




# bitwise operators -> # & ,|
print(5&6)
# -> 0101
# -> 0110
# -> 0100


print(5^5)



# ternary operators
age=20
print("above 18"if age >18 else "below 18")


# WAP to print the number is odd or not by asking input from th user

a = int(input("enter a number: "))
print("odd a" if a %2 !=0 else "even a")


#WAP to print if the user can drive or not
print("drive" if age >=21 else "below age")


# conditions in python
# if else, elif, match
if (a%2!=0):
    print("odd")
elif (a ==0):
    print("zero")
elif (a>90):
    print("'greater then 90")

else:
    print("even")



    #wap to print if the given value is fizz, buzz or fizzbuzz conditions are:
    # fizz -> divisible by 3
    #buzz -> divisible by 7
    # fizzbuzz -> number divisible by both 3 and 7



num =int(input("enter a number: "))
if num %3==0 and num %7==0:
    print("fizzbuzz")

elif num %3==0:
    print("fizz")
elif num %7==0:
    print("buzz")
else:
    print("not divisible by 3 or 7")
    if num %3==0:
        print("fizz")
    elif num %7==0:
        print("buzz")
    else:
        print ("not divisble by 3 or 7")
       
    # match statement
    day = "tuesday"
    match(day):
        case "sunday":
            print("today is sunday")
            case:"wednesday"
            print("today is wednesday")
            case








