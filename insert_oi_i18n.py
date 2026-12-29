# -*- coding: utf-8 -*-
"""把 OI 轮询开关的三条 tr! 字符串插入 i18n 目录与模板 (兼容 msgid 换行)。"""
import io

ANCHOR_TEXT = "is limiting requests from this computer"

# (msgid, msgstr, source_ref)
EN = [
    (
        "Poll open-interest data (Binance/Bybit perpetuals only)",
        "src/ui/settings/market_data.rs",
    ),
    (
        "Open-interest polling is turned off in Settings ▸ Market Data",
        "src/service/provider_message.rs",
    ),
    (
        "Open-interest polling is turned off",
        "src/ui/chart/card/error_state.rs",
    ),
]

STRINGS = {
    "de": [
        "Open-Interest-Daten abfragen (nur Binance/Bybit-Perpetuals)",
        "Open-Interest-Abfragen sind in Einstellungen ▸ Marktdaten deaktiviert",
        "Open-Interest-Abfragen sind deaktiviert",
    ],
    "es": [
        "Consultar datos de interés abierto (solo perpetuos de Binance/Bybit)",
        "El sondeo de interés abierto está desactivado en Ajustes ▸ Datos de mercado",
        "El sondeo de interés abierto está desactivado",
    ],
    "pl": [
        "Odpytuj dane o otwartej pozycji (tylko wieczne kontrakty Binance/Bybit)",
        "Odpytywanie danych o otwartej pozycji jest wyłączone w Ustawienia ▸ Dane rynkowe",
        "Odpytywanie danych o otwartej pozycji jest wyłączone",
    ],
    "ru": [
        "Опрашивать открытый интерес (только вечные фьючерсы Binance/Bybit)",
        "Опрос открытого интереса отключён в Настройки ▸ Рыночные данные",
        "Опрос открытого интереса отключён",
    ],
    "zh": [
        "轮询未平仓量数据 (仅币安/Bybit永续图)",
        "未平仓量轮询已在 设置 ▸ 行情数据 中关闭",
        "未平仓量轮询已关闭",
    ],
    "zh-Hant": [
        "輪詢未平倉量數據 (僅幣安/Bybit永續圖)",
        "未平倉量輪詢已在 設置 ▸ 行情數據 中關閉",
        "未平倉量輪詢已關閉",
    ],
    "hi": [
        "ओपन इंटरेस्ट डे�टा पोल करें (केवल बायनांस/बायबिट परपेचुअल्स)",
        "ओपन इंटरेस्ट पोलिंग को से�टिंग्स � मार्केट डेटा में बंद किया गया है",
        "ओपन इंटरेस्ट पोलिंग बंद है",
    ],
}


def block(refs, translations):
    out = []
    for (msgid, ref), msgstr in zip(EN, translations):
        out += [f'#: {ref}', f'msgid "{msgid}"', f'msgstr "{msgstr}"', '']
    return out


def process(path, translations, empty_msgstr=False):
    with io.open(path, encoding='utf-8') as handle:
        lines = handle.read().split('\n')
    if any('Poll open-interest data' in line for line in lines):
        print(f'{path}: already translated, skipping')
        return
    anchor_idx = None
    for i, line in enumerate(lines):
        if ANCHOR_TEXT in line:
            anchor_idx = i
            break
    if anchor_idx is None:
        raise SystemExit(f'{path}: anchor not found')
    j = anchor_idx + 1
    while j < len(lines) and lines[j] != '':
        j += 1
    entries = []
    for (msgid, ref), msgstr in zip(EN, translations):
        msgstr_value = msgstr if not empty_msgstr else ''
        entries += [f'#: {ref}', f'msgid "{msgid}"', f'msgstr "{msgstr_value}"', '']
    lines[j:j] = entries
    with io.open(path, 'w', encoding='utf-8', newline='\n') as handle:
        handle.write('\n'.join(lines))
    print(f'{path}: 3 entries inserted')


def main():
    process('assets/locales/messages.pot', ['', '', ''], empty_msgstr=True)
    for locale, translations in STRINGS.items():
        process(f'assets/locales/{locale}.po', translations)


if __name__ == '__main__':
    main()
