# Lambda functions are small anonymous functions defined using "lambda" keyword. They can have any number of 
# arguments but only one expression. They Are used for short operations or as arguments to higher order func

# syntax
# lambda arguments : expression

add = lambda a,b: a+b
print(type(add))
print(add(5,6))

even = lambda a: a%2 == 0
print(even(100))

# Map function - map()
# applies a function to all items in a list
# syntax : 
# map(func, list)

num = [1,2,3,4,5]
print(list(map(lambda x: x**2, num)))

# Map multiple Iterables
num1 = [1,2,3]
num2 = [4,5,6]
add_num = list(map(lambda x,y: x+y, num1,num2))
print(add_num)

# map() converts a list of strings to integers
# use map to convert strings to integer

strNum = ['1','2','3','4','5']
numerical = list(map(lambda x: int(x), strNum))
print(numerical)

def get_name(person):
    return person['name']
people = [
    {"name": "Riya", "age": 19},
    {"name": "Shreya", "age": 23}
]

print(list(map(get_name, people)))

# Filter Function
# The filter() function constructs an iterator from elements of an iterable for which a function returns true.
# Its used to filter out items from a list(or any other iterable) based on a condition
# syntax:
# filter(func, iterable)
list1 = [1,2,3,4,5,6,7,8,9,10]
print(list(filter(lambda x: x%2 == 0, list1)))
print(list(filter(lambda x: x>5 and x%2 == 0, list1)))

str1 = "Hey there I am using WhatsApp"
print(list(filter(lambda x: x.isupper() == 1, str1)))