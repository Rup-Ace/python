 # loop in Python -> continouous execution of a block of code until the condition 
 #is met
# for loop , while loop, nested loop
#breaking statement -> break, continue, pass
# data typpe -> range(start, stop, step)
# range (0 ,101, 1) -> 0 to 100
print(range(0,10,2))

for i in range(0, 11,):
    print(i)





    #print (hellow world 100)

print("hellow world",0)
print("hellow world",100)
# loops in python -> for , while loop
 # js , java -> initialization, condition, increment/decrement

for i in range(0,101):
    print("hellow world", i)


    # while loop
i = 0
while i < 101:
    print("hellow world",i)
    i += 1


# wap to print the even numbers from 0 to 100
for i in range (0, 100,2):
    print(i)

 


# wap to print the fibonacci series from 0 to 100








# nested loop -> loop inside a loop
for i in range(0, 11):
    print(f"the table of {i} is:")
    for j in range(0, 11):
        print(f"{i}*{j}= {i*j}")



        # wap to print the * pattern and also in reverse order 
        # *
        # **
        # ***
        # ****
        # ******
    for i in range(1, 6):
     print("*" * i)


     for i in range(5, 0, -1):
       print("*" * i)


       # wap too print the sum of all the numbers from 0 to 100

       total = 0
for i in range(0, 101):
    total += i
print("Sum from 0 to 100 is:", total)



num = int(input("Enter a number: "))
reverse_num = 0
while num > 0:
    digit = num % 10
    reverse_num = reverse_num * 10 + digit
    num //= 10
print("Reversed number is:", reverse_num)




# WAP to print the fibonacci series 10
a, b = 0, 1
for i in range(10):
    print(a)
    a, b = b, a + b


# wap to print the factorial of a number of your choice

num = 6
fact = 1

for i in range(1, num + 1):
    fact *= i
print("Factorial is:", fact)




#break
for i in range (0,11):
    if (i==5):
        break
    print(i)

        

#continue
for i in range (0,11):
    if (i==5):
        continue
    print(i)
 

