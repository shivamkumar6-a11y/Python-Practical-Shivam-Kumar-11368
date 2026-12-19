# Name: <Shivam Kumar> | Roll No: <11368> | Unit: 1 | Question: 1.3
# Immutable Student Gradebook Analytics (nested tuples)

PASS_MARK = 40
SUBJECTS = ("M1", "M2", "M3", "M4")


def grade_of(pct):
    if pct >= 80: return "A"
    if pct >= 65: return "B"
    if pct >= 50: return "C"
    if pct >= 40: return "D"
    return "F"


def read_float(prompt):
    while True:
        try:
            v = float(input(prompt))
            if 0 <= v <= 100:
                return v
            print("  Marks must be between 0 and 100.")
        except ValueError:
            print("  Enter a valid number.")


def main():
    n = int(input("Number of students: "))
    records = []
    for i in range(n):
        print(f"\nStudent {i + 1}")
        roll = int(input("  Roll no: "))
        name = input("  Name: ").strip()
        marks = tuple(read_float(f"  Marks in {s}: ") for s in SUBJECTS)
        records.append((roll, name, marks))
    students = tuple(records)                   # nested tuple of tuples

    results = []
    for roll, name, (m1, m2, m3, m4) in students:   # tuple unpacking
        total = m1 + m2 + m3 + m4
        pct = total / 400 * 100
        passed_all = all(m >= PASS_MARK for m in (m1, m2, m3, m4))
        results.append((roll, name, total, pct, grade_of(pct), passed_all))

    print("\n{:<6}{:<15}{:>8}{:>8}{:>7}".format("Roll", "Name", "Total", "%", "Grade"))
    print("-" * 44)
    for roll, name, total, pct, grade, _ in results:
        print(f"{roll:<6}{name:<15}{total:>8.1f}{pct:>8.2f}{grade:>7}")

    topper = max(results, key=lambda r: r[3])
    lowest = min(results, key=lambda r: r[3])
    print(f"\nTopper        : {topper[1]} ({topper[3]:.2f}%)")
    print(f"Lowest scorer : {lowest[1]} ({lowest[3]:.2f}%)")

    print("\nSubject-wise averages:")
    for subject, col in zip(SUBJECTS, zip(*(s[2] for s in students))):
        print(f"  {subject}: {sum(col) / len(col):.2f}")

    print("\nStudents passing all subjects:", sum(1 for r in results if r[5]))

    ranked = tuple(r[1] for r in sorted(results, key=lambda r: r[3], reverse=True))
    print("Ranked names:", ranked)


if __name__ == "__main__":
    main()
