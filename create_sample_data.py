"""Create sample data for testing the system without web scraping."""

import json
from pathlib import Path
from config import Config


def create_sample_data():
    """Create sample D2R data for testing."""

    sample_data = {
        "runewords": [
            {
                "name": "隱秘 (Stealth)",
                "runes": ["特爾 (Tal)", "艾司 (Eth)"],
                "item_type": "盔甲",
                "level": 17,
                "properties": [
                    "魔法傷害減少 3",
                    "施法速度加快 25%",
                    "+6 敏捷",
                    "+15 最大耐力",
                    "毒素抗性 +15%",
                    "再生速度 +15%"
                ],
                "description": "隱秘是一個早期非常實用的符文之語，適合用於盔甲類裝備。需要塔爾和艾司符文，可以在普通難度中期取得。提供施法速度和基礎抗性。"
            },
            {
                "name": "精神 (Spirit)",
                "runes": ["塔爾 (Tal)", "瑟爾 (Thul)", "歐特 (Ort)", "艾米 (Amn)"],
                "item_type": "盾牌/劍",
                "level": 25,
                "properties": [
                    "+2 所有技能",
                    "施法速度加快 25-35%",
                    "+55% 快速擊中恢復",
                    "+250 防禦對飛彈",
                    "+22 體力",
                    "+89-112 魔法",
                    "冰冷抗性 +35%",
                    "閃電抗性 +35%",
                    "毒素抗性 +35%",
                    "+3-8 魔法吸取",
                    "攻擊者受到傷害 3"
                ],
                "description": "精神是遊戲中最受歡迎的符文之語之一，適合法師職業。可以製作在4孔盾牌或4孔劍上。提供大量施法速度和技能加成。"
            },
            {
                "name": "洞察 (Insight)",
                "runes": ["拉爾 (Ral)", "提爾 (Tir)", "塔爾 (Tal)", "索爾 (Sol)"],
                "item_type": "長柄武器/法杖",
                "level": 27,
                "properties": [
                    "等級 12-17 冥想靈氣",
                    "+35% 快速施法速度",
                    "+200-260% 增強傷害",
                    "+9 最小傷害",
                    "180-250% 魔法加成",
                    "+23 力量",
                    "所有抗性 +5-10",
                    "攻擊速度 +75%",
                    "+1-6 致命打擊（每等級）"
                ],
                "description": "洞察最重要的屬性是冥想靈氣，可以快速恢復魔法值。通常給僱傭兵使用，為主角提供魔法恢復。適合製作在4孔長柄武器。"
            },
            {
                "name": "謎團 (Enigma)",
                "runes": ["傑 (Jah)", "伊司 (Ith)", "貝 (Ber)"],
                "item_type": "盔甲",
                "level": 65,
                "properties": [
                    "+2 所有技能",
                    "+45% 快速奔跑/行走",
                    "+1 傳送",
                    "+750-775 防禦",
                    "+0.75 力量（每等級）",
                    "增加最大生命 5%",
                    "傷害減少 8%",
                    "+14 生命（每等級）",
                    "15% 傷害轉換為魔法",
                    "魔法獲得量（基於角色等級）"
                ],
                "description": "謎團是遊戲中最頂級的符文之語之一，最重要的是提供了傳送技能。這讓任何職業都能使用傳送，大幅提升移動效率。需要極為珍貴的傑和貝符文。"
            },
            {
                "name": "無限 (Infinity)",
                "runes": ["貝 (Ber)", "馬爾 (Mal)", "貝 (Ber)", "伊司 (Ist)"],
                "item_type": "長柄武器",
                "level": 63,
                "properties": [
                    "50% 機率施展等級 20 連鎖閃電",
                    "等級 12 信念靈氣",
                    "+35% 快速施法速度",
                    "+255-325% 增強傷害",
                    "-(45-55)% 敵人閃電抗性",
                    "40% 提升擊中率",
                    "增加生命竊取 0.5（每角色等級）",
                    "30% 機率打出致命一擊",
                    "防止怪物自療",
                    "所有抗性 +5-10"
                ],
                "description": "無限主要用於僱傭兵，其信念靈氣可以大幅降低敵人閃電抗性，對閃電系法師極為重要。需要2個貝符文，製作成本極高。"
            }
        ],
        "runes": [
            {
                "name": "艾爾 (El)",
                "level": 11,
                "properties": [
                    "武器: +50 攻擊準確率, +1 輕傷害",
                    "盔甲: +15 防禦, +1 輕傷害"
                ],
                "description": "艾爾是第1號符文，等級11。是最基礎的符文之一，可以在普通難度的女伯爵處獲得。"
            },
            {
                "name": "艾司 (Eth)",
                "level": 15,
                "properties": [
                    "武器: -25% 目標防禦",
                    "盔甲: 再生魔法 15%"
                ],
                "description": "艾司是第5號符文，等級15。常用於製作隱秘符文之語。"
            },
            {
                "name": "塔爾 (Tal)",
                "level": 17,
                "properties": [
                    "武器: +75 毒素傷害（持續5秒）",
                    "盔甲: 毒素抗性 +30%"
                ],
                "description": "塔爾是第7號符文，等級17。是精神和隱秘符文之語的重要組成部分。"
            },
            {
                "name": "歐特 (Ort)",
                "level": 21,
                "properties": [
                    "武器: +1-50 閃電傷害",
                    "盔甲: 閃電抗性 +30%"
                ],
                "description": "歐特是第9號符文，等級21。用於製作精神符文之語。"
            },
            {
                "name": "艾米 (Amn)",
                "level": 25,
                "properties": [
                    "武器: 7% 生命竊取",
                    "盔甲: 攻擊者受到傷害 14"
                ],
                "description": "艾米是第11號符文，等級25。是精神符文之語的最後一個符文。"
            },
            {
                "name": "傑 (Jah)",
                "level": 65,
                "properties": [
                    "武器: 忽略目標防禦",
                    "盔甲: 增加最大生命 5%"
                ],
                "description": "傑是第31號符文，等級65。極為稀有的高級符文，用於製作謎團等頂級符文之語。"
            },
            {
                "name": "貝 (Ber)",
                "level": 63,
                "properties": [
                    "武器: 20% 機率施展致命一擊",
                    "盔甲: 傷害減少 8%"
                ],
                "description": "貝是第30號符文，等級63。最稀有和最有價值的符文之一，用於製作謎團和無限等頂級符文之語。"
            },
            {
                "name": "索爾 (Sol)",
                "level": 27,
                "properties": [
                    "武器: +9 最小傷害",
                    "盔甲: 傷害減少 7"
                ],
                "description": "索爾是第12號符文，等級27。用於製作洞察符文之語。"
            }
        ],
        "items": []
    }

    # Ensure data directory exists
    Config.ensure_directories()

    # Save to file
    filepath = Config.DATA_DIR / "d2r_data.json"
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(sample_data, f, ensure_ascii=False, indent=2)

    print(f"測試資料已建立: {filepath}")
    print(f"包含 {len(sample_data['runewords'])} 個符文之語")
    print(f"包含 {len(sample_data['runes'])} 個符文")
    print("\n你現在可以執行: python build_vectordb.py")


if __name__ == "__main__":
    create_sample_data()
