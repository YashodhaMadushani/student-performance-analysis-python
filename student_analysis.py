import csv

maths_marks = []
science_marks = []
english_marks = []

with open('student_marks.csv', 'r') as file:
    reader = csv.DictReader(file)

    for row in reader:
        maths_marks.append(int(row['Maths']))
        science_marks.append(int(row['Science']))
        english_marks.append(int(row['English']))

print("Average Maths Marks:", sum(maths_marks) / len(maths_marks))
print("Highest Science Mark:", max(science_marks))
print("Lowest English Mark:", min(english_marks))





