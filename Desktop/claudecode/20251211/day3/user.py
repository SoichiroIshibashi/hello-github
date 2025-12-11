#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Day 3 レッスン: ユーザー管理モジュール
検索の練習用サンプルコード
"""

class User:
    """ユーザークラス"""

    def __init__(self, user_id, name, email):
        self.user_id = user_id
        self.name = name
        self.email = email
        self.is_active = True

    def activate(self):
        """ユーザーをアクティブにする"""
        self.is_active = True
        return True

    def deactivate(self):
        """ユーザーを非アクティブにする"""
        self.is_active = False
        return True

    def update_email(self, new_email):
        """メールアドレスを更新"""
        if "@" not in new_email:
            raise ValueError("Invalid email address")
        self.email = new_email
        return True

    def get_info(self):
        """ユーザー情報を取得"""
        return {
            'type': 'user',
            'user_id': self.user_id,
            'name': self.name,
            'email': self.email,
            'is_active': self.is_active
        }


def create_user(name, email):
    """新しいユーザーを作成"""
    import uuid
    user_id = str(uuid.uuid4())
    return User(user_id, name, email)


def find_user_by_email(users, email):
    """メールアドレスでユーザーを検索"""
    for user in users:
        if user.email == email:
            return user
    return None
