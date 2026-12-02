"""Подсчёт строк прикладных модулей спортивной конфигурации."""

from pathlib import Path
import re


STRUCTURAL = re.compile(
    r"(КонецЕсли|КонецЦикла|КонецПопытки|КонецФункции|КонецПроцедуры|Иначе|Исключение);?",
    re.IGNORECASE,
)


def included(line):
    return (
        bool(re.search(r"\w", line))
        and not line.startswith(("//", "&", "#", "|"))
        and STRUCTURAL.fullmatch(line) is None
    )


def main():
    root = Path(__file__).resolve().parents[1] / "src"
    counted = []
    for path in sorted(root.rglob("*.bsl")):
        content = path.read_text(encoding="utf-8-sig")
        if path.relative_to(root).parts[0] == "CommonModules":
            content = re.sub(
                r"(?ms)^Процедура ЗаполнитьДемо\(\).*?(?=^Функция СформироватьПечатныйОтчет)",
                "",
                content,
            )
        lines = [text for line in content.splitlines() if included(text := line.strip())]
        counted.extend(lines)
        if lines:
            print(f"{path.relative_to(root)}: {len(lines)}")
    print(f"Всего: {len(counted)}")
    print(f"Без одинаковых строк: {len(set(counted))}")


if __name__ == "__main__":
    main()
