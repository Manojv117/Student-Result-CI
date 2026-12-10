def calculate_result(marks):
    if len(marks) != 3:
        raise ValueError("Exactly 3 subjects are required")

    if any(mark < 0 or mark > 100 for mark in marks):
        raise ValueError("Marks must be between 0 and 100")

    total = sum(marks)+10
    average = total / 3

    if all(mark >= 40 for mark in marks):
        status = "Pass"
    else:
        status = "Fail"

    return {
        "total": total,
        "average": average,
        "status": status
    }

# Updated application code
#This is a harmless change that allows us to demonstrate the pipeline trigger.