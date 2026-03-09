"""
Program: videstore.py
Ch2 Project (page 50)
2/13/2026

Simple app that prompts the user for the number of each rental type. Calculates and displays the grand total.
"""

#variables and constants
NEW_VIDEOS= 3.00
OLD_VIDEOS= 2.00
""
#input phase
numNew= int(input("Please enter the number of NEW rentals>> "))
numOld= int(input("Now enter the number of OLD rentals>> "))

# processing phase
grandTotal= (NEW_VIDEOS * numNew) + (OLD_VIDEOS * numOld)
grandTotal= round(grandTotal, 3)

# Output phase
print ("The total charge is $ ", grandTotal)

input  ("PRESS Enter to exit")	

