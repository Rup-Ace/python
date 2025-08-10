#string manipulation


name = "John"
print ("john doe")
print ("john\\n doe")
print ("john\t doe")
print("hi my name is john")

print(name)
 ##string slicing
print(name[0])
(name[0:6:1])
print(name[-1: -6:-1])




#string methods
print(name.upper())
print(name.lower())
print(name.title())
print(name.strip())
print(name.replace("John", "Jane"))


one = "hellow world"
two ="HELLOW WORLD"
three ="hellow world"
four = "12345"
print (one.upper())
print (two.lower())
print (three.title())
print(two.strip())

print(two.split())
print(one.title())
print(three.isupper())
print(one.istitle())
print(one.islower())
print(one.isalpha())
print(one.isdigit())
print(four.isdigit())
print(four.isnumeric())
print(four.isalnum())
print(four.isdecimal())
print(four.isidentifier())
print(four.isprintable())
print(four.isascii())

print(one.count)
print(four.isalnum())


 # WAP to print if the given value is palindrome or not

a="121"
if a==a[::-1]:
    print("Palindrome")
else:
    print("Not Palindrome")




     # list in python
list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9]
     
     # index and length
print(list1)
print(list1.index(5))
list1.append(10)
print(list1)
print(10 in list1)

list1.sort()
print(list1)
list1.reverse()
print(list1)
list1.sort(reverse=True)
print(list1)


# tuple in python
tup1 = (1, 2, 3, 4, 5, 6, 7, 8, 9.1,1,1,1,1,1,1,1)
print(tup1)

list2 = [10]
print(list2)
  
print(tup1.count(1))
print(tup1.index(5))




# wap to add items in tuple by converting  tuple to list use append to add th item  and then convert it back to tuple
tup3 = (1, 2, 3, 4)
list3 = list(tup3)
list3.append(5)
tup3 = tuple(list3)
print(tup3)
print(type(tup3))

#looping for tuple and list
for i in tup3:
    print(i)


    for i in list1:
        print(i)
list1.clear()
print(list1)

        #set -> collection of unique values
set1 = {1, 2, 3, 4, 5, 6, 7, 8, 9,2,2,1,3,4,5,6,7,8,9}
print(set1)

# set methods ->add, remove, discard, pop, clear
set1.add(10)
print(set1)
set1.remove(5)
print(set1)
set1.pop()
print(set1)
set2= (5, 6, 7, 8, 9)
set4 = set1.intersection(set2)
print(set4)
set5 = set1.difference(set2)
list1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 1, 2, 3,4,5,6,7]
unique_values = set(list1)
print(unique_values)




#DIC in python
dict1 = {
    "name": "John Doe",
    "age": 30,
    "city": "New York"
}
print(dict1)
print(dict1["name" ])
dict1["name"]= "shishir"
print(dict1["name"])

# dict mehods -> keys, values, items, get, pop, update, clear
print(dict1.keys())
print(dict1.values())
print(dict1.items())
print(dict1.get("age"))
print(dict1.pop("age"))
print(dict1)



# update the dict
dict1.update({name: "John Doe","age": 30, "city": "New York"})
print(dict1)


#wap to print th ekeys and values and in the dict(name: "John Doe", age: 30, city: "New York"
for key, value in dict1.items():
    print(f"{key} : {value}")




    
