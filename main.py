# ======================================
# Corporate Talent & Payroll Management
# ======================================

def calculate_bonus(base_salary, performance_rating):
    """
    Calculate employee bonus based on performance.
    """

    if performance_rating == 5:
        bonus_percentage = 0.20
    elif performance_rating >= 3:
        bonus_percentage = 0.10
    else:
        bonus_percentage = 0.0

    bonus_amount = base_salary * bonus_percentage
    return bonus_amount


def calculate_tax(gross_salary):
    """
    Calculate tax based on gross salary.
    """

    if gross_salary > 7000:
        tax_percentage = 0.15
    elif gross_salary >= 3000:
        tax_percentage = 0.10
    else:
        tax_percentage = 0.0

    tax_amount = gross_salary * tax_percentage
    return tax_amount


def main_hr_app():
    print("=" * 45)
    print(" Corporate Talent & Payroll System ")
    print("=" * 45)

    # Employee Name
    employee_name = input("Enter Employee Name: ").strip()

    if employee_name == "":
        print("Employee name cannot be empty.")
        return

    # Department
    department = input("Enter Department: ").strip()

    if department == "":
        print("Department cannot be empty.")
        return

    # Base Salary
    try:
        base_salary = float(input("Enter Base Salary (EGP): "))
    except ValueError:
        print("Please enter a valid salary.")
        return

    if base_salary < 0:
        print("Salary cannot be negative.")
        return

    # Performance Rating
    try:
        performance_rating = int(input("Enter Performance Rating (1-5): "))
    except ValueError:
        print("Rating must be a number.")
        return

    if performance_rating < 1 or performance_rating > 5:
        print("Rating must be between 1 and 5.")
        return

    # Process
    bonus = calculate_bonus(base_salary, performance_rating)
    gross_salary = base_salary + bonus
    tax = calculate_tax(gross_salary)
    net_salary = gross_salary - tax

    # Output
    print("\n" + "=" * 45)
    print("PAYROLL STATEMENT")
    print("=" * 45)
    print(f"Employee Name      : {employee_name}")
    print(f"Department         : {department}")
    print(f"Base Salary        : {base_salary:.2f} EGP")
    print(f"Performance Rating : {performance_rating}")
    print(f"Bonus              : {bonus:.2f} EGP")
    print(f"Gross Salary       : {gross_salary:.2f} EGP")
    print(f"Tax                : {tax:.2f} EGP")
    print("-" * 45)
    print(f"Net Salary         : {net_salary:.2f} EGP")
    print("=" * 45)


if __name__ == "__main__":
    main_hr_app()