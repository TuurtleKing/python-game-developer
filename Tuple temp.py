




temperature = (28, 31, 29, 34, 32, 27, 30, 35, 26, 33)

print("Day 2 to Day 5:", temperature[1:5])
print("maximum temperature:", max(temperature))
print("minimum temperature:", min(temperature))
#days_above_30 = sum(1 for temp in temperature if temp > 30)
count=0
for temp in temperature:
    if temp>=30:
        count=count+1
print(count)
#print("days above 30°C:", days_above_30)
temp_list = list(temperature)
temp_list.append(29)
print("updated list:", temp_list)





























#Create tuple named temperature with 10 daily temperatures
# 2. Print temperatures from day 2 to day 5 using slicing (index 1 to 4)
# 3. Find the maximum and minimum temperatures
# 4. Count how many days the temperature was above 30°C
# 5. Convert the tuple into a list and add a new temperature