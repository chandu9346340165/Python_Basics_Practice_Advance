# calculating average
def avg_marks(*marks):
    total_number_of_marks = len(marks)
    return sum(marks) / total_number_of_marks

print(avg_marks(85, 45, 85, 56, 64, 74))