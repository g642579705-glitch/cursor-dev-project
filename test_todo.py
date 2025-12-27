#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
待办事项应用测试脚本
"""

import os
import json
from todo import TodoApp

# 测试用的数据文件
TEST_DATA_FILE = "test_todos.json"


def cleanup():
    """清理测试文件"""
    if os.path.exists(TEST_DATA_FILE):
        os.remove(TEST_DATA_FILE)


def test_add_todo():
    """测试添加待办事项"""
    print("\n测试 1: 添加待办事项...")
    app = TodoApp(TEST_DATA_FILE)

    todo1 = app.add_todo("学习 Python", "完成 Python 基础教程")
    assert todo1["id"] == 1
    assert todo1["title"] == "学习 Python"
    assert todo1["description"] == "完成 Python 基础教程"
    assert todo1["completed"] is False

    todo2 = app.add_todo("买菜")
    assert todo2["id"] == 2
    assert todo2["title"] == "买菜"

    print("✅ 添加待办事项测试通过")


def test_list_todos():
    """测试列出待办事项"""
    print("\n测试 2: 列出待办事项...")
    app = TodoApp(TEST_DATA_FILE)

    todos = app.get_todos("all")
    assert len(todos) == 2

    pending = app.get_todos("pending")
    assert len(pending) == 2

    completed = app.get_todos("completed")
    assert len(completed) == 0

    print("✅ 列出待办事项测试通过")


def test_toggle_todo():
    """测试切换完成状态"""
    print("\n测试 3: 切换完成状态...")
    app = TodoApp(TEST_DATA_FILE)

    # 标记为完成
    todo = app.toggle_todo(1)
    assert todo is not None
    assert todo["completed"] is True

    # 再次切换为未完成
    todo = app.toggle_todo(1)
    assert todo["completed"] is False

    # 测试不存在的 ID
    todo = app.toggle_todo(999)
    assert todo is None

    print("✅ 切换完成状态测试通过")


def test_filter_todos():
    """测试筛选功能"""
    print("\n测试 4: 筛选待办事项...")
    app = TodoApp(TEST_DATA_FILE)

    # 标记第一个为完成
    app.toggle_todo(1)

    all_todos = app.get_todos("all")
    assert len(all_todos) == 2

    pending = app.get_todos("pending")
    assert len(pending) == 1
    assert pending[0]["id"] == 2

    completed = app.get_todos("completed")
    assert len(completed) == 1
    assert completed[0]["id"] == 1

    print("✅ 筛选待办事项测试通过")


def test_delete_todo():
    """测试删除待办事项"""
    print("\n测试 5: 删除待办事项...")
    app = TodoApp(TEST_DATA_FILE)

    # 删除存在的待办事项
    result = app.delete_todo(1)
    assert result is True

    todos = app.get_todos("all")
    assert len(todos) == 1
    assert todos[0]["id"] == 2

    # 删除不存在的待办事项
    result = app.delete_todo(999)
    assert result is False

    print("✅ 删除待办事项测试通过")


def test_persistence():
    """测试数据持久化"""
    print("\n测试 6: 数据持久化...")

    # 创建新应用并添加数据
    app1 = TodoApp(TEST_DATA_FILE)
    app1.add_todo("测试持久化", "测试数据是否保存")

    # 创建另一个应用实例，应该能读取之前的数据
    app2 = TodoApp(TEST_DATA_FILE)
    todos = app2.get_todos("all")
    assert len(todos) == 2  # 之前有 1 个，现在新加 1 个

    # 验证 JSON 文件内容
    with open(TEST_DATA_FILE, 'r', encoding='utf-8') as f:
        data = json.load(f)
        assert len(data) == 2
        assert isinstance(data, list)

    print("✅ 数据持久化测试通过")


def run_all_tests():
    """运行所有测试"""
    print("=" * 60)
    print("🧪 开始运行待办事项应用测试")
    print("=" * 60)

    try:
        cleanup()

        test_add_todo()
        test_list_todos()
        test_toggle_todo()
        test_filter_todos()
        test_delete_todo()
        test_persistence()

        print("\n" + "=" * 60)
        print("✅ 所有测试通过！")
        print("=" * 60)

    except AssertionError as e:
        print(f"\n❌ 测试失败: {e}")
        return False
    except Exception as e:
        print(f"\n❌ 发生错误: {e}")
        return False
    finally:
        cleanup()

    return True


if __name__ == "__main__":
    success = run_all_tests()
    exit(0 if success else 1)
