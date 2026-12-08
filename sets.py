numbers=[12,32,21,21,42,54,65,12,45,65,45,6,4,6,4,4,]
change=set(numbers)
print(change)
print(type(change))
num={323,23,232,23,232,323}
print(num)
print(type(num))
num.add(88)
print(num)
num.remove(88)
print(num)
num.discard(58)
print(num)
fruits={"oranges","strawberrys","apples","mango","lemon"}
citrusfruits={"oranges","pamelos","lemon","grapefruit"}
#union
print(fruits.union(citrusfruits))
print(fruits|citrusfruits)
#intersection
print(fruits.intersection(citrusfruits))
print(fruits&citrusfruits)
#difference
print(fruits.difference(citrusfruits))
print(fruits-citrusfruits)
print(citrusfruits.difference(fruits))
#symmetric diffrence
print(fruits.symmetric_difference(citrusfruits))
print(citrusfruits^fruits)






#Student1 takes Math, Science and English
#Student2 takes Science, History and Spanish
#Create two sets to store the subjects taken by the two students
#Find common subjects. intersection
#Find all subjects taken by both students. union
#Find subjects only chosen by student1. difference
#Check if both students have exactly the same set of subjects. ==

student1={"maths","science","english"}
student2={"science","history","spanish"}
print(student1.intersection(student2))
print(student1.union(student2))
print(student1.difference(student2))
print(student1==student2)