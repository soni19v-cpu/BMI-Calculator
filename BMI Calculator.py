def calculate_bmi(weight_kg, height_m):
    """
    Calculates the Body Mass Index (BMI).

    Args:
        weight_kg (float): The person's weight in kilograms.
        height_m (float): The person's height in meters.

    Returns:
        float: The calculated BMI value.
    """
    if height_m <= 0:
        raise ValueError("Height cannot be zero or negative.")
    bmi = weight_kg / (height_m ** 2)
    return bmi

def interpret_bmi(bmi):
    """
    Interprets the BMI value and returns a category.

    Args:
        bmi (float): The calculated BMI value.

    Returns:
        str: The BMI category (e.g., "Underweight", "Normal", "Overweight", "Obesity").
    """
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 25:
        return "Normal"
    elif 25 <= bmi < 30:
        return "Overweight"
    else:
        return "Obesity"

if __name__ == "__main__":
    try:
        weight = float(input("Enter your weight in kilograms: "))
        height_cm = float(input("Enter your height in centimeters: "))

        height_m = height_cm / 100  # Convert height from cm to meters

        bmi_value = calculate_bmi(weight, height_m)
        bmi_category = interpret_bmi(bmi_value)

        print(f"\nYour BMI is: {bmi_value:.2f}")
        print(f"You are categorized as: {bmi_category}")

    except ValueError as e:
        print(f"Error: {e}. Please enter valid numerical values for weight and height.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
