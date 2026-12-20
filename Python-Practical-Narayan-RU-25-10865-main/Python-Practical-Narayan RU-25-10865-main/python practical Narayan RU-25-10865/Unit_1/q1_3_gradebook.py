# Name: Piyush Kumar | Roll No: RU-25-10964 | Unit: 1 | Question: 1.3
def get_grade(p):
    if p >= 90: return "A"
    if p >= 75: return "B"
    if p >= 60: return "C"
    if p >= 40: return "D"
    return "F"

n = int(input("Number of students: "))
records = []
for _ in range(n):
    roll = input("Roll No: ")
    name = input("Name: ")
    marks = tuple(int(input(f"Mark {i+1}: ")) for i in range(4))
    records.append((roll, name, marks))
data = tuple(records)

results = []
passed_all = 0
sub_totals = [0, 0, 0, 0]

print("\nStudent Report:")
for roll, name, marks in data:
    total = sum(marks)
    pct = total / 4
    grade = get_grade(pct)
    if all(m >= 40 for m in marks):
        passed_all += 1
    for i in range(4):
        sub_totals[i] += marks[i]
    results.append((pct, name))
    print(f"{roll} | {name} | Total: {total} | {pct:.1f}% | Grade: {grade}")

results.sort(reverse=True)
ranked = tuple(name for _, name in results)
print("\nTopper:", results[0][1], f"({results[0][0]:.1f}%)")
print("Lowest:", results[-1][1], f"({results[-1][0]:.1f}%)")
print("Subject Averages:", [round(s / n, 1) for s in sub_totals])
print("Passed All Subjects:", passed_all)
print("Ranked Names:", ranked)
