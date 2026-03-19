# str1 = "Sumit"
# length = len(str1)
# print(length)
# print(str1[0])
# print(str1[4])

# str1[0] = "s" # this will give an error because strings are immutable in python


str = input("Enter a value:")
mid = len(str) //2
output1 = str[mid-1:mid+2]
print(output1)

output2 = str[-2:]
print(output2)
