#traditional logic
def find_squre(num):
    result = num*num
    print(result)
find_squre(4)

#lamda> annomenous function
#find square of each number from list
data=[2,3,4,5]
result=[x*x for x in data]
print(result)
#find even number from list
result1=[x for x in data if x % 2 == 0]
print(result1)
#find square of all even numbers
result2=[x*x for x in data if x % 2 == 0]
print(result2)
#find cube of all even numbers
result3=[x*x*x for x in data if x % 2 == 0]
print(result3)