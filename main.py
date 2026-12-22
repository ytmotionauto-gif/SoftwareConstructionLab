def calculate_average(marks):
    """Return the average of a list of marks."""
    return sum(marks) / len(marks)


if __name__ == "__main__":
    marks = [78, 85, 91, 66]
    print("Marks:", marks)
    print("Average:", calculate_average(marks))
