# Health Calculator

def get_user_input():
    """
    This function prompts the user for their height, weight, age, and gender,
    and returns the values after basic validation.
    """
    try:
        height_str = input("请输入您的身高（米）: ")
        weight_str = input("请输入您的体重（公斤）: ")
        age_str = input("请输入您的年龄: ")
        gender_str = input("请输入您的性别 (男/女): ").lower()

        height = float(height_str)
        weight = float(weight_str)
        age = int(age_str)

        if gender_str not in ["男", "女"]:
            print("请输入有效的性别 ('男' 或 '女').")
            return None, None, None, None

        if height <= 0 or weight <= 0 or age <= 0:
            print("身高, 体重和年龄都必须是正数。")
            return None, None, None, None

        return height, weight, age, gender_str

    except ValueError:
        print("请输入有效的数字。")
        return None, None, None, None

def calculate_bmi(weight, height):
    """Calculates BMI."""
    return weight / (height * height)

def classify_bmi(bmi):
    """Classifies BMI according to Chinese standards."""
    if bmi < 18.5:
        return "体重过轻"
    elif 18.5 <= bmi < 24:
        return "正常范围"
    elif 24 <= bmi < 28:
        return "超重"
    else:
        return "肥胖"

def calculate_body_fat(bmi, age, gender):
    """
    Calculates body fat percentage using a common formula.
    Gender: '男' for male, '女' for female.
    """
    gender_factor = 1 if gender == '男' else 0
    body_fat_percentage = (1.20 * bmi) + (0.23 * age) - (10.8 * gender_factor) - 5.4
    return body_fat_percentage

def classify_body_fat(body_fat, gender):
    """Provides a general classification for body fat percentage."""
    if gender == '男':
        if body_fat < 15:
            return "偏瘦"
        elif 15 <= body_fat <= 20:
            return "标准"
        elif 20 < body_fat <= 25:
            return "偏胖"
        else:
            return "肥胖"
    else:  # 女
        if body_fat < 25:
            return "偏瘦"
        elif 25 <= body_fat <= 30:
            return "标准"
        elif 30 < body_fat <= 35:
            return "偏胖"
        else:
            return "肥胖"

def display_bmi_standards():
    """Displays the BMI classification standards for reference."""
    print("\n--- BMI 分类标准 (中国标准) ---")
    print("体重过轻: BMI < 18.5")
    print("正常范围: 18.5 <= BMI < 24")
    print("超重:     24 <= BMI < 28")
    print("肥胖:     BMI >= 28")
    print("---------------------------------")

if __name__ == "__main__":
    height, weight, age, gender = get_user_input()
    if height:
        bmi = calculate_bmi(weight, height)
        bmi_class = classify_bmi(bmi)

        body_fat = calculate_body_fat(bmi, age, gender)
        body_fat_class = classify_body_fat(body_fat, gender)

        print("\n--- 计算结果 ---")
        print(f"您的BMI是: {bmi:.2f} - {bmi_class}")
        print(f"您的体脂率是: {body_fat:.2f}% - {body_fat_class}")

        display_bmi_standards()
