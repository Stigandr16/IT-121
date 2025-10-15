# The goal is to use a map to store the number of hours per week 
# you should study for each class. Then enter how many days per 
# week and average hours per day you actually study. 
# Add up the hours in the map and divide by the study days per week 
# to figure out the average hours per day you should be studying. 
# If you are studying at least as many hours per day as you should be,
# then you are studying enough.

classHrs = {"class 1": 0, "class 2": 0, "class 3": 0}

loop_val = 1
while loop_val <= 3:
    classHrs[f"class{loop_val}"] = int(input(f"Enter the number of hours you should study for class {loop_val}: "))
    loop_val += 1

while True:
    studyDays = int(input("Enter the number of days you study per week: "))
    if not studyDays in range(1, 8):
        print("Error: Invalid number of days")
        continue

    studyHrs = int(input("Enter the average number of hours you study per day: "))
    if not studyHrs in range(0, 25):
        print("Error: Invalid number of hours")
        continue

    break

neededTotalHrs = sum(classHrs.values()) / studyDays

avgStudyHrs = studyHrs / studyDays

print("You spend an average of", avgStudyHrs, "studying per day")
print("You should be studying", neededTotalHrs, "hours per day")

if neededTotalHrs <= avgStudyHrs:
    print("You are studying enough")
else:
    print("You need to study more")