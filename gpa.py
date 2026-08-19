total = 0
count = 0

with open("grades.csv") as f:
    for line in f:
        parts = line.strip().split(",")
        subject = parts[0]
        score = int(parts[1])
        total = total + score
        count = count + 1

average = total / count
print(f"You have {count} classes.")
print(f"Your average score is {average}.")c