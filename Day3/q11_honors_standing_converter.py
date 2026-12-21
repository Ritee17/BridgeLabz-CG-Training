"""
University Ending Score & Honors Standing Converter

Converts 3 subject marks (out of 100) into a percentage and a 10-point score
(percentage / 10), then decides the standing:
    - Any subject below 40                          -> Fail
    - Score >= 8.5 and every subject >= 50          -> First Division with Distinction
    - Score >= 6.0                                  -> First Division
    - Score >= 4.0                                  -> Pass
    - Below 4.0                                     -> Fail
"""

SUBJECT_COUNT = 3
MAX_MARKS = 100
SUBJECT_FAIL_BELOW = 40
DISTINCTION_SUBJECT_FLOOR = 50


def academic_standing(marks, score):
    """Return the standing for the given marks and 10-point score."""
    if min(marks) < SUBJECT_FAIL_BELOW:
        return "Fail"
    if score >= 8.5 and min(marks) >= DISTINCTION_SUBJECT_FLOOR:
        return "First Division with Distinction"
    if score >= 6.0:
        return "First Division"
    if score >= 4.0:
        return "Pass"
    return "Fail"


def main():
    marks_text = input(f"Marks ({SUBJECT_COUNT} subjects, comma separated): ")

    try:
        marks = [float(mark) for mark in marks_text.replace(",", " ").split()]
    except ValueError:
        print("Invalid input. Please enter numeric marks.")
        return

    if len(marks) != SUBJECT_COUNT:
        print(f"Please enter exactly {SUBJECT_COUNT} marks.")
        return
    if any(mark < 0 or mark > MAX_MARKS for mark in marks):
        print(f"Each mark must be between 0 and {MAX_MARKS}.")
        return

    percentage = sum(marks) / (SUBJECT_COUNT * MAX_MARKS) * 100
    score = percentage / 10.0
    standing = academic_standing(marks, score)

    print(f"Percentage: {percentage:.2f}% | Score: {score:.2f}/10 | Standing: {standing}")


if __name__ == "__main__":
    main()
