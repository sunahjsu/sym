import os
from dotenv import load_dotenv

# 加载本地环境变量（读取密码）
load_dotenv()
# 从.env文件获取正确密码（Secret）
VALID_PASSWORD = os.getenv("APP_PASSWORD")

def add(a: float, b: float) -> float:
    """加法计算核心函数"""
    return a + b

def main():
    print("=== 带密码验证的终端加法器 ===")
    
    # 密码验证步骤
    user_input_password = input("请输入密码：")
    if user_input_password != VALID_PASSWORD:
        print(" 密码错误，程序退出")
        return  # 验证失败则退出
    
    # 验证通过后执行加法
    try:
        num1 = float(input("请输入第一个数字："))
        num2 = float(input("请输入第二个数字："))
        result = add(num1, num2)
        print(f" 计算结果：{num1} + {num2} = {result}")
    except ValueError:
        print(" 错误：请输入有效的数字（整数或小数）")

if __name__ == "__main__":
    main()