# Instructions: Read bill amount and number of people; calculate equal share per person.
# Expected behaviour / test: 1200, 4 -> 300 each

bill = float(input("Enter bill amount:"))
person = int(input("Enter total number of persons:"))

bpp= bill / person
print("bill for each peron:", round(bpp,2))