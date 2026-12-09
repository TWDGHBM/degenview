# -*- coding: utf-8 -*-
"""Insert the two new tr! messages into the i18n catalogs and template."""
import io

REF = "src/ui/settings/pine_studio/mod.rs"

HOW = "How long a script may run before DegenView stops it. Applies to new runs at once."
DEADLINE = "Script Evaluation Deadline"

# locale -> (how_long translation, deadline translation)
TRANSLATIONS = {
    "de": (
        "Wie lange ein Skript laufen darf, bevor DegenView es stoppt. Gilt sofort für neue Läufe.",
        "Zeitlimit für die Skriptausführung",
    ),
    "es": (
        "Cuánto tiempo puede ejecutarse un script antes de que DegenView lo detenga. Se aplica de inmediato a las nuevas ejecuciones.",
        "Límite de evaluación de scripts",
    ),
    "ru": (
        "Сколько времени скрипт может выполняться, прежде чем DegenView его остановит. Применяется к новым запускам сразу.",
        "Лимит выполнения скриптов",
    ),
    "zh": (
        "脚本在 DegenView 停止它之前可以运行多久。立即适用于新的运行。",
        "脚本执行时限",
    ),
    "hi": (
        "स्�क्रिप्ट कि�तनी देर तक चल सकती है इससे पहले कि DegenView इसे रोक दे। नई रनों पर तुरंत ला�ागू होता है।",
        "स्�क्रिप्ट मूल्यांकन समय सीमा",
    ),
}


def entry(msgid, msgstr):
    return ["#: %s" % REF, 'msgid "%s"' % msgid, 'msgstr "%s"' % msgstr, ""]


def process(path, how_str, deadline_str):
    with io.open(path, encoding="utf-8") as handle:
        lines = handle.read().split("\n")
    anchor = 'msgid "How it works"'
    if anchor not in lines:
        raise SystemExit("%s: anchor not found" % path)
    index = lines.index(anchor) + 2
    lines[index:index] = entry(DEADLINE, deadline_str) + entry(HOW, how_str)
    with io.open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write("\n".join(lines))


def main():
    process("assets/locales/messages.pot", "", "")
    for locale, (how, limit) in TRANSLATIONS.items():
        process("assets/locales/%s.po" % locale, how, limit)
    print("inserted into messages.pot and 5 catalogs")


if __name__ == "__main__":
    main()
