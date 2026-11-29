marks = [78, 35, 92, 40, 61]
t = tuple(marks)

print("List:", marks)
print("Tuple:", t)
print(type(marks))
print(type(t))
print("Highest:", max(marks))
print("Lowest:", min(marks))

count = 0
#counting
if marks[0] >= 40:
    count += 1
if marks[1] >= 40:
    count += 1
if marks[2] >= 40:
    count += 1
if marks[3] >= 40:
    count += 1
if marks[4] >= 40:
    count += 1

print("Students scored at least 40:", count)
#checking range
if min(marks) >= 0 and max(marks) <= 100:
    print("Valid range: True")
else:
    print("Valid range: False")
#change 1 in each list and tuple
marks[0] = 85
print("Modified list:", marks)
t[0] = 85
print("Modified tuple:", t)

# List can be changed (Mutable)
# Tuple cannot be changed (Immutable)