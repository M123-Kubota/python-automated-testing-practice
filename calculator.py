# 【単価と数量から金額を計算するプログラム】

def calculate_amount(unit_price, quantity):     # calculate_amount（カルキュレイト・アマウント）：金額を計算する unit_price（ユニット・プライス）：単価 と quantity（クオンティティ）：数量 を受け取る関数
    amount = unit_price * quantity      # 単価と数量をかけて金額を計算して、amount（アマウント）という箱に入れる

    return amount   # 計算した金額を呼び出し元に返す

