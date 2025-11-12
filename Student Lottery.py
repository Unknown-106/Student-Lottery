# Student Lottery
# Azhi Amin
# 12/11/2025
# OCR AS Computer Science

import random

#allows the user to input the names of the students participating in the Student Lottery and create a list of their names
def createList():
    try:
        add = None
        list = []
        add = str(input("Enter a student's first name whom you'd like to enter into the student lottery (type 'End' to stop): "))
        list.append(add)
        while (add != "End" and add != "end") or (len(list) < 3):
            add = str(input("Enter another student's first name (type 'End' to stop): "))
            list.append(add)
            if add == "End" or add == "end":
                list.pop((len(list)-1))
                if len(list) < 3:
                    print("There aren't enough students participating in the Student Lottery for it to take place. More participants are required.")
        return list
    except Exception as e:
        print("Error occurred:",e)

#randomly selects 3 unique names from the list of participating students
def selection(enteredList):
    try:
        winners = []
        picked = 0
        for i in range(0,3):
            picked = random.randint(0,(len(enteredList)-1))
            winners.append(enteredList[picked])
            enteredList.pop(picked)
        return winners
    except Exception as e:
        print("Error occurred:",e)


#executes createList(), outputs the list of names entered into the lottery, executes selection(enteredList), and finally outputs the names of the 3 unique winners of the lottery
def main():
    try:
        enteredList = createList()
        print(f"The students entered into the Student Lottery are as follows: {(", ".join(enteredList))}.")
        winners = selection(enteredList)
        winners = ", ".join(winners)
        print(f"The three winners are {winners}.")
    except Exception as e:
        print("Error occurred:",e)

#program starts here
if (__name__ == "__main__"):
    main()
