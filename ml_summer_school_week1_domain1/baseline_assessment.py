"""A short self-check. Enter your score only after attempting each section."""
sections = ["Python fundamentals", "Logical reasoning", "Data literacy"]
results = {}
print("Week 1 Baseline Assessment")
print("Attempt your own questions/tasks first, then enter your score. Maximum: 10 each.")
for section in sections:
    while True:
        try:
            score = int(input(f"{section} score (0-10): "))
            if 0 <= score <= 10:
                results[section] = score
                break
            print("Enter a score from 0 to 10.")
        except ValueError:
            print("Please enter a whole number.")
with open("baseline_results.txt", "w", encoding="utf-8") as file:
    file.write("Week 1 Baseline Results\n")
    for section, score in results.items():
        file.write(f"{section}: {score}/10\n")
    file.write(f"Total: {sum(results.values())}/30\n")
print("\nResults:")
for section, score in results.items():
    print(f"{section}: {score}/10")
print(f"Total: {sum(results.values())}/30")
print("Saved to baseline_results.txt")
