
def stats(marks):
    average = sum(marks) / len(marks)
    highest = max(marks)
    lowest = min(marks)

    return average, highest, lowest


marks = [85, 90, 75, 60, 95]

avg, high, low = stats(marks)

print("Average:", avg)
print("Highest:", high)
print("Lowest:", low)
