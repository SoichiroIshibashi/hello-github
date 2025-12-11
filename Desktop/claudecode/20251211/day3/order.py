#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Day 3 レッスン: 注文管理モジュール
検索の練習用サンプルコード
"""

from datetime import datetime

class Order:
    """注文クラス"""

    def __init__(self, order_id, user_id):
        self.order_id = order_id
        self.user_id = user_id
        self.items = []
        self.total = 0
        self.status = "pending"
        self.created_at = datetime.now()

    def add_item(self, product_id, quantity, price):
        """商品を追加"""
        item = {
            'product_id': product_id,
            'quantity': quantity,
            'price': price
        }
        self.items.append(item)
        self.total += price * quantity
        return True

    def remove_item(self, product_id):
        """商品を削除"""
        for i, item in enumerate(self.items):
            if item['product_id'] == product_id:
                self.total -= item['price'] * item['quantity']
                self.items.pop(i)
                return True
        return False

    def confirm_order(self):
        """注文を確定"""
        if not self.items:
            raise ValueError("Cannot confirm empty order")
        self.status = "confirmed"
        return True

    def cancel_order(self):
        """注文をキャンセル"""
        self.status = "cancelled"
        return True

    def get_info(self):
        """注文情報を取得"""
        return {
            'type': 'order',
            'order_id': self.order_id,
            'user_id': self.user_id,
            'items': self.items,
            'total': self.total,
            'status': self.status,
            'created_at': self.created_at
        }


def create_order(user_id):
    """新しい注文を作成"""
    import uuid
    order_id = str(uuid.uuid4())
    return Order(order_id, user_id)


def find_orders_by_user(orders, user_id):
    """ユーザーIDで注文を検索"""
    results = []
    for order in orders:
        if order.user_id == user_id:
            results.append(order)
    return results
