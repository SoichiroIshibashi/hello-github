#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Day 2 レッスン: シンプルなToDoアプリ
ファイル操作の基本を学ぶためのサンプルプログラム
"""

class TodoApp:
    """ToDoアプリケーションのメインクラス"""

    def __init__(self):
        """初期化"""
        self.todos = []

    def add_todo(self, task):
        """
        新しいタスクを追加

        Args:
            task (str): 追加するタスク
        """
        todo_item = {
            'id': len(self.todos) + 1,
            'task': task,
            'completed': False
        }
        self.todos.append(todo_item)
        return todo_item

    def list_todos(self):
        """すべてのタスクを表示"""
        if not self.todos:
            print("[INFO] タスクがありません")
            return

        print("\n" + "=" * 50)
        print("  ToDoリスト")
        print("=" * 50)
        for todo in self.todos:
            status = "[完了]" if todo['completed'] else "[未完了]"
            print(f"{todo['id']}. {status} {todo['task']}")
        print()

    def complete_todo(self, todo_id):
        """
        タスクを完了にする

        Args:
            todo_id (int): 完了するタスクのID
        """
        for todo in self.todos:
            if todo['id'] == todo_id:
                todo['completed'] = True
                print(f"[OK] タスク {todo_id} を完了しました")
                return True
        print(f"[ERROR] タスク {todo_id} が見つかりません")
        return False

    def delete_todo(self, todo_id):
        """
        タスクを削除する

        Args:
            todo_id (int): 削除するタスクのID
        """
        for i, todo in enumerate(self.todos):
            if todo['id'] == todo_id:
                deleted_task = self.todos.pop(i)
                print(f"[OK] タスク '{deleted_task['task']}' を削除しました")
                return True
        print(f"[ERROR] タスク {todo_id} が見つかりません")
        return False

    def edit_todo(self, todo_id, new_task):
        """
        タスクの内容を編集する

        Args:
            todo_id (int): 編集するタスクのID
            new_task (str): 新しいタスク内容
        """
        for todo in self.todos:
            if todo['id'] == todo_id:
                old_task = todo['task']
                todo['task'] = new_task
                print(f"[OK] タスクを更新しました")
                print(f"     変更前: '{old_task}'")
                print(f"     変更後: '{new_task}'")
                return True
        print(f"[ERROR] タスク {todo_id} が見つかりません")
        return False


def main():
    """メイン関数"""
    app = TodoApp()

    # サンプルタスクを追加
    print("[INFO] Day 2 レッスン: ToDoアプリのデモ")
    app.add_todo("Claude Codeの基本操作を学ぶ")
    app.add_todo("Writeツールを使う")
    app.add_todo("Editツールを使う")
    app.add_todo("複数ファイルを編集する")

    # リストを表示
    app.list_todos()

    # 最初のタスクを完了
    app.complete_todo(1)

    # 更新されたリストを表示
    app.list_todos()

    # 2番目のタスクを削除（Edit機能のテスト）
    print("[INFO] タスク2を削除します...")
    app.delete_todo(2)

    # 最終的なリストを表示
    app.list_todos()

    # タスクの編集機能をテスト
    print("[INFO] タスク3の内容を編集します...")
    app.edit_todo(3, "Editツールを完全にマスターする")

    # 編集後のリストを表示
    app.list_todos()


if __name__ == "__main__":
    main()
