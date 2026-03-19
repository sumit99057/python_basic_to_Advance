# you are given a list of programming languages:
# languages = ["Python", "Java", "C++", "Python", "Java", "C"]
# Convert in into a set and print how many unique languages sumit knows.

programmingList = ["Python", "Java", "C++", "Python", "Java", "C"]
print(type(programmingList))
print(programmingList)
print("Sumit knows these many languages: ", len(programmingList))

# how to convert list into set

programmingSet = set(programmingList)
print(type(programmingSet))
print(programmingSet)
print("Sumit knows these many languages: ", len(programmingSet))