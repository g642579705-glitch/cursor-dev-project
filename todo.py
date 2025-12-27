#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
待办事项管理应用
功能：添加、完成、删除、列出和筛选待办事项
使用 JSON 文件存储数据
"""

import json
import os
from datetime import datetime
from typing import List, Dict, Optional


class TodoApp:
    """待办事项管理类"""

    def __init__(self, data_file: str = "todos.json"):
        """
        初始化待办事项应用

        Args:
            data_file: JSON 数据文件路径
        """
        self.data_file = data_file
        self.todos: List[Dict] = []
        self.load_todos()

    def load_todos(self) -> None:
        """从 JSON 文件加载待办事项"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    self.todos = json.load(f)
            except json.JSONDecodeError:
                print(f"警告：无法解析 {self.data_file}，创建新文件")
                self.todos = []
        else:
            self.todos = []

    def save_todos(self) -> None:
        """保存待办事项到 JSON 文件"""
        with open(self.data_file, 'w', encoding='utf-8') as f:
            json.dump(self.todos, f, ensure_ascii=False, indent=2)

    def add_todo(self, title: str, description: str = "") -> Dict:
        """
        添加新的待办事项

        Args:
            title: 待办事项标题
            description: 待办事项描述

        Returns:
            新创建的待办事项字典
        """
        todo = {
            "id": self._get_next_id(),
            "title": title,
            "description": description,
            "completed": False,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        }
        self.todos.append(todo)
        self.save_todos()
        return todo

    def _get_next_id(self) -> int:
        """获取下一个待办事项 ID"""
        if not self.todos:
            return 1
        return max(todo["id"] for todo in self.todos) + 1

    def toggle_todo(self, todo_id: int) -> Optional[Dict]:
        """
        切换待办事项的完成状态

        Args:
            todo_id: 待办事项 ID

        Returns:
            更新后的待办事项，如果未找到则返回 None
        """
        todo = self._find_todo_by_id(todo_id)
        if todo:
            todo["completed"] = not todo["completed"]
            todo["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self.save_todos()
        return todo

    def delete_todo(self, todo_id: int) -> bool:
        """
        删除待办事项

        Args:
            todo_id: 待办事项 ID

        Returns:
            True 表示删除成功，False 表示未找到
        """
        todo = self._find_todo_by_id(todo_id)
        if todo:
            self.todos.remove(todo)
            self.save_todos()
            return True
        return False

    def get_todos(self, filter_status: str = "all") -> List[Dict]:
        """
        获取待办事项列表

        Args:
            filter_status: 筛选状态 ("all", "pending", "completed")

        Returns:
            待办事项列表
        """
        if filter_status == "pending":
            return [todo for todo in self.todos if not todo["completed"]]
        elif filter_status == "completed":
            return [todo for todo in self.todos if todo["completed"]]
        else:
            return self.todos

    def _find_todo_by_id(self, todo_id: int) -> Optional[Dict]:
        """
        根据 ID 查找待办事项

        Args:
            todo_id: 待办事项 ID

        Returns:
            待办事项字典，如果未找到则返回 None
        """
        for todo in self.todos:
            if todo["id"] == todo_id:
                return todo
        return None


def print_todo(todo: Dict) -> None:
    """
    打印单个待办事项

    Args:
        todo: 待办事项字典
    """
    status = "✓" if todo["completed"] else "○"
    print(f"\n[{status}] ID: {todo['id']} - {todo['title']}")
    if todo["description"]:
        print(f"    描述: {todo['description']}")
    print(f"    创建时间: {todo['created_at']}")
    if todo["completed"]:
        print(f"    完成时间: {todo['updated_at']}")


def print_todos(todos: List[Dict]) -> None:
    """
    打印待办事项列表

    Args:
        todos: 待办事项列表
    """
    if not todos:
        print("\n暂无待办事项")
        return

    print(f"\n共有 {len(todos)} 个待办事项：")
    print("-" * 60)
    for todo in todos:
        print_todo(todo)
    print("-" * 60)


def main():
    """主函数 - 命令行界面"""
    app = TodoApp()

    while True:
        print("\n" + "=" * 60)
        print("📝 待办事项管理应用")
        print("=" * 60)
        print("\n请选择操作：")
        print("  1. 添加新待办事项")
        print("  2. 列出所有待办事项")
        print("  3. 列出待完成的事项")
        print("  4. 列出已完成的事项")
        print("  5. 标记待办事项为完成/未完成")
        print("  6. 删除待办事项")
        print("  0. 退出")
        print("-" * 60)

        choice = input("\n请输入选项 (0-6): ").strip()

        if choice == "1":
            # 添加新待办事项
            title = input("请输入待办事项标题: ").strip()
            if not title:
                print("❌ 标题不能为空！")
                continue
            description = input("请输入描述（可选，直接回车跳过）: ").strip()
            todo = app.add_todo(title, description)
            print(f"\n✅ 成功添加待办事项 (ID: {todo['id']})")
            print_todo(todo)

        elif choice == "2":
            # 列出所有待办事项
            todos = app.get_todos("all")
            print_todos(todos)

        elif choice == "3":
            # 列出待完成的事项
            todos = app.get_todos("pending")
            print("\n📋 待完成的事项：")
            print_todos(todos)

        elif choice == "4":
            # 列出已完成的事项
            todos = app.get_todos("completed")
            print("\n✅ 已完成的事项：")
            print_todos(todos)

        elif choice == "5":
            # 切换完成状态
            try:
                todo_id = int(input("请输入待办事项 ID: ").strip())
                todo = app.toggle_todo(todo_id)
                if todo:
                    status = "已完成" if todo["completed"] else "未完成"
                    print(f"\n✅ 成功将待办事项 {todo_id} 标记为{status}")
                    print_todo(todo)
                else:
                    print(f"\n❌ 未找到 ID 为 {todo_id} 的待办事项")
            except ValueError:
                print("\n❌ 请输入有效的数字 ID")

        elif choice == "6":
            # 删除待办事项
            try:
                todo_id = int(input("请输入要删除的待办事项 ID: ").strip())
                confirm = input(f"确认删除待办事项 {todo_id}? (y/n): ").strip().lower()
                if confirm == 'y':
                    if app.delete_todo(todo_id):
                        print(f"\n✅ 成功删除待办事项 {todo_id}")
                    else:
                        print(f"\n❌ 未找到 ID 为 {todo_id} 的待办事项")
                else:
                    print("\n取消删除操作")
            except ValueError:
                print("\n❌ 请输入有效的数字 ID")

        elif choice == "0":
            # 退出程序
            print("\n👋 再见！")
            break

        else:
            print("\n❌ 无效的选项，请重新选择")


if __name__ == "__main__":
    main()
