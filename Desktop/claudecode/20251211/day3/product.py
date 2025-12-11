#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Day 3 レッスン: 商品管理モジュール
検索の練習用サンプルコード
"""

class Product:
    """商品クラス"""

    def __init__(self, product_id, name, price):
        self.product_id = product_id
        self.name = name
        self.price = price
        self.stock = 0

    def add_stock(self, quantity):
        """在庫を追加"""
        if quantity <= 0:
            raise ValueError("Quantity must be positive")
        self.stock += quantity
        return self.stock

    def remove_stock(self, quantity):
        """在庫を減らす"""
        if quantity > self.stock:
            raise ValueError("Not enough stock")
        self.stock -= quantity
        return self.stock

    def update_price(self, new_price):
        """価格を更新"""
        if new_price < 0:
            raise ValueError("Price cannot be negative")
        self.price = new_price
        return True

    def get_info(self):
        """商品情報を取得"""
        return {
            'type': 'product',
            'product_id': self.product_id,
            'name': self.name,
            'price': self.price,
            'stock': self.stock
        }


def create_product(name, price):
    """新しい商品を作成"""
    import uuid
    product_id = str(uuid.uuid4())
    return Product(product_id, name, price)


def find_product_by_name(products, name):
    """名前で商品を検索"""
    results = []
    for product in products:
        if name.lower() in product.name.lower():
            results.append(product)
    return results
