# LIST COMPREHRNSION ON PYTHON -> OUT[UT IS A LIST  
list1 = [1,2,3,4,5]
for i in list1:
    print (i * 2)
    

    # expression -> [expression for item in iterable]
    
    # expression -> [expression for item in iterable if condition]
output1 = [i*2 for i in list1 if i%2 ==0]
print(output1)


# wap to print th square of even numbers from 1 to 100


squares = [i**2 for i in range (1,101) if i % 2 ==0]
print(squares)




# wap to print the multiplication table of 7 using listt comprehension
list1 = [1,2,3,4,5,6,7,8,9,10]
for i in list1:
    print(i*7)
    [print(f"7 * {i} = {7*i}"for i in range (1,11))]


    # calculator aap using fun -> add , sub, divide, mul, **,  //, %, exit and ask the 3 input for the user 2 will be number and 1
    #will be option and recursion to call th efunction again and afain until th user wants to exit
#
        



        

# list comprehension in python -> output is a list
# like ternary operator similar to one line code ok
list1 = [1,2,3,4,5]
for i in list1:
    print(i * 2)

# expression -> [expression for item in iterable ]
# expression -> [expression for item in iterable if condition]
output1 = [i*2 for i in list1 if i % 2 == 0]
print(output1)

# wap to print the square of even numbers from 1 to 100
output1 = [i**2 for i in range(0,101) if i % 2 == 0]
print(output1)
# wap to print the multiplication table of 7 using list comprehension
[print(f"7 * {i} = {7*i}") for i in range(1,11)]




# global and local variables in python
abc =10
def name():
    bcd = 20   # local variables

    print("this is a name function")
    return abc+bcd
    print(bcd)

    print(name())
    print(abc)



# wap to print factorial of a number  using recursion