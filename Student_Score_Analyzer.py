
students = [
    ("Riya", 85),
    ("Aman", 72),
    ("Neha", 48),
    ("Vikram", 95),
    ("Sara", 67),
    ("Karan", 43),
    ("Pooja", 88),
    ("Ramesh", 59),
    ("Tina", 49),
    ("Ali", 78)
]


def top_students(n):
    # Sort by score in descending order
    sorted_list = sorted(students, key=lambda x: x[1], reverse=True)
    return sorted_list[:n]



scores = [score for _, score in students]
average_score = sum(scores) / len(students)
print(f"Average Score of all students: {average_score:.2f}")



with open("remedial.txt", "w") as file:
    for name, score in students:
        if score < 50:
            file.write(name + "\n")

print("remedial.txt file created successfully with low-scoring students.\n")
print("Top 3 Students:")
for student in top_students(3):
    print(student)
