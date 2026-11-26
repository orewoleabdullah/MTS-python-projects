"""
CGPA Calculator
Calculates semester GPA and class of degree like a Nigerian university (5.0 scale).
"""


def get_text(prompt):
    """Ask for text and keep asking until it is not empty."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Error: This field cannot be empty.")


def get_positive_int(prompt, minimum=1, maximum=None):
    """Ask for a whole number within a range until valid."""
    while True:
        try:
            value = int(input(prompt).strip())
            if value < minimum or (maximum is not None and value > maximum):
                raise ValueError
            return value
        except ValueError:
            if maximum is None:
                print(f"Error: Enter a whole number of {minimum} or more.")
            else:
                print(f"Error: Enter a whole number from {minimum} to {maximum}.")


def get_score(prompt):
    """Ask for a score between 0 and 100 until valid."""
    while True:
        try:
            score = float(input(prompt).strip())
            if 0 <= score <= 100:
                return score
            print("Error: Score must be between 0 and 100.")
        except ValueError:
            print("Error: Enter a valid number.")


def score_to_grade(score):
    """Convert a score to (grade, grade point)."""
    if score >= 70:
        return "A", 5
    elif score >= 60:
        return "B", 4
    elif score >= 50:
        return "C", 3
    elif score >= 45:
        return "D", 2
    elif score >= 40:
        return "E", 1
    return "F", 0


def class_of_degree(gpa):
    """Return the class of degree for a GPA on a 5.0 scale."""
    if gpa >= 4.50:
        return "First Class"
    elif gpa >= 3.50:
        return "Second Class Upper"
    elif gpa >= 2.40:
        return "Second Class Lower"
    elif gpa >= 1.50:
        return "Third Class"
    elif gpa >= 1.00:
        return "Pass"
    return "Fail"


def collect_courses(count):
    """Collect course details and return a list of course dictionaries."""
    courses = []
    for i in range(1, count + 1):
        print(f"\n--- Course {i} of {count} ---")
        code = get_text("Course code (e.g. CSC 101): ").upper()
        unit = get_positive_int("Credit unit (e.g. 3): ", 1, 10)
        score = get_score("Score (0 - 100): ")
        grade, point = score_to_grade(score)
        courses.append({
            "code": code,
            "unit": unit,
            "score": score,
            "grade": grade,
            "point": point,
            "weighted": unit * point,
        })
    return courses


def calculate_results(courses):
    """Return total units, total grade points and GPA."""
    total_units = sum(c["unit"] for c in courses)
    total_points = sum(c["weighted"] for c in courses)
    gpa = total_points / total_units if total_units else 0.0
    return total_units, total_points, gpa


def build_report(name, department, courses, total_units, total_points, gpa):
    """Build the result text shown on screen and saved to file."""
    lines = [
        "=" * 55,
        "SEMESTER RESULT",
        "=" * 55,
        f"Name       : {name}",
        f"Department : {department}",
        "-" * 55,
        f"{'Course':<12}{'Unit':<6}{'Score':<8}{'Grade':<7}{'Point':<7}{'GP'}",
        "-" * 55,
    ]
    for c in courses:
        lines.append(
            f"{c['code']:<12}{c['unit']:<6}{c['score']:<8.1f}"
            f"{c['grade']:<7}{c['point']:<7}{c['weighted']}"
        )
    lines += [
        "-" * 55,
        f"Total Credit Units : {total_units}",
        f"Total Grade Points : {total_points}",
        f"GPA                : {gpa:.2f}",
        f"Class of Degree    : {class_of_degree(gpa)}",
        "=" * 55,
    ]
    return "\n".join(lines)


def save_result(name, report):
    """Save the report to a text file named after the student."""
    safe_name = "".join(ch if ch.isalnum() else "_" for ch in name).strip("_")
    filename = f"{safe_name or 'student'}_result.txt"
    try:
        with open(filename, "w", encoding="utf-8") as file:
            file.write(report + "\n")
        print(f"\nResult saved to {filename}")
    except OSError as error:
        print(f"\nCould not save the file: {error}")


def main():
    print("=== CGPA CALCULATOR ===\n")
    name = get_text("Enter your name: ")
    department = get_text("Enter your department: ")
    count = get_positive_int("How many courses are you offering? ", 1, 30)

    courses = collect_courses(count)
    total_units, total_points, gpa = calculate_results(courses)
    report = build_report(name, department, courses, total_units, total_points, gpa)

    print("\n" + report)
    save_result(name, report)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nProgram stopped. Goodbye!")