def calculate_average(marks):
    """Return the average of a list of marks."""
    return sum(marks) / len(marks)


def get_grade(average):
    """Return a letter grade for an average mark."""
    if average >= 85:
        return "A"
    if average >= 70:
        return "B"
    if average >= 50:
        return "C"
    return "F"


def highest_mark(marks):
    """Return the highest mark in the list."""
    return max(marks)


if __name__ == "__main__":
    marks = [78, 85, 91, 66]
    average = calculate_average(marks)
    print("Marks:", marks)
    print("Average:", average)
    print("Grade:", get_grade(average))
    print("Highest:", highest_mark(marks))
