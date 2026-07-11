# -*- coding: utf-8 -*-
"""
Генерация озвучки для приложения «СЛОГИ» нейроголосом Microsoft (edge-tts).
Бесплатно, без API-ключей.

Запуск:
    pip3 install edge-tts
    python3 generate_audio.py

Результат: папка audio/ с mp3 рядом с index.html.

Голоса на выбор (поменяй VOICE ниже):
    ru-RU-SvetlanaNeural  — женский, мягкий (рекомендую для детей)
    ru-RU-DmitryNeural    — мужской
"""
import asyncio
import os

import edge_tts

VOICE = "ru-RU-SvetlanaNeural"
OUT_DIR = "audio"

# === Тот же словарь, что в index.html (добавишь слова там — добавь и тут) ===
WORDS = {
    2: [["МА","МА"],["ПА","ПА"],["КОШ","КА"],["РЫ","БА"],["ЛИ","СА"],["КО","ЗА"],
        ["ЛУ","НА"],["ВО","ДА"],["НЕ","БО"],["МО","РЕ"],["КА","ША"],["РО","ЗА"],
        ["ЗИ","МА"],["ЛЕ","ТО"],["МИШ","КА"],["ЁЛ","КА"],["ЗА","ЯЦ"],["ГРУ","ША"],
        ["ВИШ","НЯ"],["ЛИ","МОН"],["БА","НАН"],["АР","БУЗ"],["ЖУ","КИ"],["ЧА","СЫ"]],
    3: [["СО","БА","КА"],["КО","РО","ВА"],["МА","ШИ","НА"],["МО","ЛО","КО"],
        ["ЯБ","ЛО","КО"],["РА","ДУ","ГА"],["БА","БОЧ","КА"],["У","ЛИТ","КА"],
        ["СА","МО","ЛЁТ"],["КРО","КО","ДИЛ"],["ОБ","ЛА","КО"],["ДЕ","РЕ","ВО"],
        ["ПО","МИ","ДОР"],["КА","РАН","ДАШ"],["ЛО","ШАД","КА"],["КУ","РИ","ЦА"],
        ["ПИ","РОЖ","НОЕ"],["ГИ","ТА","РА"],["РА","КЕ","ТА"],["БА","РА","БАН"],
        ["КО","ЛЕ","СО"]],
    4: [["ЧЕ","РЕ","ПА","ХА"],["ВЕ","ЛО","СИ","ПЕД"],["ГУ","СЕ","НИ","ЦА"],
        ["ПО","МИ","ДО","РЫ"],["ТЕ","ЛЕ","ВИ","ЗОР"],["ПИ","А","НИ","НО"],
        ["О","БЕ","ЗЬЯ","НА"],["МО","РО","ЖЕ","НОЕ"],["ПА","РО","ВО","ЗИК"],
        ["ПО","ПУ","ГАЙ","ЧИК"],["КА","РУ","СЕ","ЛИ"],["БЕ","ГЕ","МО","ТИК"],
        ["ПИ","РА","МИД","КА"]],
}

# Служебные фразы приложения (ключ = имя файла без .mp3)
PHRASES = [
    "молодец",
    "ой попробуй ещё",
    "собери слово",
    "ура ты прошёл все слова",
    "2 слога", "3 слога", "4 слога",
]

def collect():
    """Собираем: все уникальные слоги + целые слова."""
    syllables, words = set(), set()
    for group in WORDS.values():
        for w in group:
            words.add("".join(w).lower())
            for s in w:
                syllables.add(s.lower())
    return sorted(syllables), sorted(words)

async def gen(text: str, filename: str, rate: str):
    path = os.path.join(OUT_DIR, filename + ".mp3")
    if os.path.exists(path):
        print(f"  skip {filename}.mp3 (уже есть)")
        return
    tts = edge_tts.Communicate(text, VOICE, rate=rate)
    await tts.save(path)
    print(f"  ok   {filename}.mp3")

async def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    syllables, words = collect()

    print(f"Голос: {VOICE}")
    print(f"Слогов: {len(syllables)}, слов: {len(words)}, фраз: {len(PHRASES)}\n")

    print("-- Слоги (медленно) --")
    for s in syllables:
        # точка заставляет голос произнести слог чётко с законченной интонацией
        await gen(s + ".", s, rate="-30%")

    print("-- Слова --")
    for w in words:
        await gen(w + ".", w, rate="-15%")

    print("-- Фразы --")
    for p in PHRASES:
        await gen(p + "!", p, rate="+0%")

    total = len([f for f in os.listdir(OUT_DIR) if f.endswith(".mp3")])
    print(f"\nГотово! mp3-файлов в {OUT_DIR}/: {total}")

if __name__ == "__main__":
    asyncio.run(main())
