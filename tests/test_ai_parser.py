"""0C 負責：AI 解讀層（ai_parser.py）的測試。

這一層不呼叫真的 AI：直接把「AI 可能的回覆」交給 parse_reply()，檢查整理出來的欄位。
上面兩個是老師的範例；請在「第一輪」「第二輪」下面加上你的測試。
"""
import pytest

import ai_parser


# ---------------- 範例（老師提供）----------------
def test_parse_standard_reply():
    result = ai_parser.parse_reply("登記|雨傘|圖書館", "我在圖書館撿到一把傘")
    assert result["action"] == "登記"
    assert result["category"] == "雨傘"


@pytest.mark.parametrize("reply, user_text, field, expected", [
    ("", "隨便說說", "action", "未知"),
])
def test_parse_reply_fields(reply, user_text, field, expected):
    assert ai_parser.parse_reply(reply, user_text)[field] == expected


# ---------------- 第一輪：請從這裡開始加 ----------------

# 1. 特殊符號處理
def test_parse_special_symbols():
    result = ai_parser.parse_reply(
        "【登記】|【雨傘】|圖書館。",
        "我在圖書館撿到雨傘"
    )
    assert result["action"] == "登記"


# 2. 擷取認領編號
def test_parse_item_id():
    result = ai_parser.parse_reply(
        "認領|未知|未知",
        "我要認領 3 號"
    )
    assert result["item_id"] == 3


# 3. 正常類別辨識
def test_parse_valid_category():
    result = ai_parser.parse_reply(
        "查詢|耳機|教室",
        "我要找耳機"
    )
    assert result["category"] == "耳機"


# 4. 不合法地點
def test_parse_invalid_location():
    result = ai_parser.parse_reply(
        "查詢|耳機|月球",
        "我要找耳機"
    )
    assert result["location"] == "未知"


# 5. 正常地點辨識
def test_parse_valid_location():
    result = ai_parser.parse_reply(
        "登記|水壺|餐廳",
        "我在餐廳撿到水壺"
    )
    assert result["location"] == "餐廳"


# 6. 不合法類別
def test_parse_invalid_category():
    result = ai_parser.parse_reply(
        "查詢|飛機|教室",
        "我要找飛機"
    )
    assert result["category"] == "未知"


# ---------------- 第二輪：邊界與錯誤情況 ----------------