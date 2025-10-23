values = [1, 2, 'Rahul', 5]

print(values)

values.insert(3,'Shetty')

print(values[3])
print (values[-1])
print(values[1:3])
values.append(3)
print(values)

values[0]= 9
print(values)
del values[0]
print(values)

#Tuple - same as list but immutable

a=(1, 2, 3)

print (a)


# dictionary - same like hashmap, key value pair

a= {1:"abc", "p":"Anuja"}

print(a["p"])

dict = {}

dict["firstname"] = "Mandar"
print(dict)
#print(dict["firstname"])

# Assignment
fruits = "apple", "banana", "cherry", "date", "elderberry"
print(fruits[0])
print(fruits[-1])
print(fruits[1:3])


fruits = "apple", "banana", "cherry", "date", "elderberry"
print("First fruit:" ,fruits[0])
print("Last fruit:" ,fruits[-1])
print("Fruits from index 1 to 2: " , fruits[1:3])

#tuple assignment

person=(25,"Rahul", 4.5)
print("Age:" , person[0])

car = {"make": "Toyota",

       "model": "Camry",

       "year": 2020,

       "color": "Blue"}

print("Car model:", car["model"])
# Step 3: Add a new key 'owner' with value "Rahul"
car["owner"] = "Rahul"
car["animal"]="Dog"

# Step 4: Print the updated dictionary
print("Updated car dictionary:", car)