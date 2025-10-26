import os
from dotenv import load_dotenv
import pytest
from calc import add, main

# 加载测试环境的密码（从.env读取）
load_dotenv()
TEST_PASSWORD = os.getenv("APP_PASSWORD")

# 测试加法核心逻辑（无依赖，直接验证函数）
def test_add_basic():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0.5, 0.5) == 1.0
    assert add(-2.5, 3.5) == 1.0

# 测试密码验证（正确密码场景）
def test_password_correct(monkeypatch, capsys):
    # 模拟用户输入：先输入正确密码，再输入两个数字
    inputs = [TEST_PASSWORD, "5", "3"]
    monkeypatch.setattr("builtins.input", lambda _: inputs.pop(0))
    
    main()  # 执行主程序
    captured = capsys.readouterr()  # 捕获终端输出
    assert " 计算结果：5.0 + 3.0 = 8.0" in captured.out  # 验证成功输出

# 测试密码验证（错误密码场景）
def test_password_wrong(monkeypatch, capsys):
    # 模拟用户输入错误密码
    monkeypatch.setattr("builtins.input", lambda _: "wrong_password")
    
    main()
    captured = capsys.readouterr()
    assert " 密码错误，程序退出" in captured.out  # 验证失败输出

# 测试数字输入错误场景
def test_invalid_number_input(monkeypatch, capsys):
    # 模拟：正确密码 → 第一个数字输入非数字
    inputs = [TEST_PASSWORD, "abc", "3"]  # "abc"是无效数字
    monkeypatch.setattr("builtins.input", lambda _: inputs.pop(0))
    
    main()
    captured = capsys.readouterr()
    assert " 错误：请输入有效的数字" in captured.out  # 验证错误提示