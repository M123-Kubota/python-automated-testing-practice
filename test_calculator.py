# 【金額計算プログラムを自動で確認するプログラム】

import unittest     # unittest（ユニットテスト：プログラムを自動で確認する機能）を取り込む

from calculator import calculate_amount     # calculator.py から金額を計算する関数を取り込む

class TestCalculateAmount(unittest.TestCase):   # TestCalculateAmount（テスト・カルキュレイト・アマウント：金額計算をテストするまとまり）unittest.TestCase（ユニットテスト・テストケース：自動テストを作るための土台） 金額計算をテストするグループ
    def test_calculate_amount(self):    # test_calculate_amount（テスト・カルキュレイト・アマウント：金額計算をテストする）金額計算が正しいか確認テストをする。
        self.assertEqual(calculate_amount(300, 2), 600)  # 300円×2個の計算結果が600円になるか確認する.

    def test_calculate_amount_another(self):    # test_calculate_amount_another（テスト・カルキュレイト・アマウント・アナザー：別の金額計算を確認するテスト）
        self.assertEqual(calculate_amount(500, 3), 1500)  # 500円×3個の計算結果が1,500円になるか確認する.

    def test_zero_quantity(self):  # 数量が0個の場合の計算を確認するテスト
        self.assertEqual(calculate_amount(500, 0), 0)  # 500円×0個の計算結果が0円になるか確認する.
