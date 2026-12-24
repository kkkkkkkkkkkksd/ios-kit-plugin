#!/usr/bin/env python3
"""Подготовить локальный плагин для установки в ChatGPT на macOS или Codex."""

import argparse
import errno
import hashlib
import json
from pathlib import Path
import shutil
import sys

SOURCE = Path(__file__).resolve().parent.parent
# Identify the retired 2.7.0 profile without publishing its project-specific filename.
RETIRED_PROFILE_NAME_SHA256 = "786e94d583de2d2079ecc370e2be4510c028f2258fb435bf4f4694a5886cd0fd"
RETIRED_REVIEW_NAME_SHA256 = "b8cc998e37bc4accd8f72b9b0d7ca75f60ee5992e523459105197f06654913c6"


class RussianArgumentParser(argparse.ArgumentParser):
    def error(self, message):
        message = message.replace("unrecognized arguments:", "неизвестные аргументы:")
        message = message.replace("expected one argument", "ожидается одно значение")
        message = message.replace("argument --home:", "аргумент --home:")
        self.print_usage(sys.stderr)
        self.exit(2, "Ошибка: " + message + "\n")

    def format_usage(self):
        return super().format_usage().replace("usage:", "Использование:", 1)

    def format_help(self):
        return super().format_help().replace("usage:", "Использование:", 1)


def install(home):
    target = home / ".codex/plugins/ios-layout-kit"
    catalog = home / ".agents/plugins/marketplace.json"
    if catalog.exists():
        data = json.loads(catalog.read_text())
        if not isinstance(data, dict) or not isinstance(data.get("plugins"), list):
            raise ValueError("Существующий каталог плагинов должен содержать массив plugins")
        if not data.get("name"):
            raise ValueError("В существующем каталоге плагинов должно быть поле name")
    else:
        data = {"name": "personal-local", "interface": {"displayName": "Personal Local"},
                "plugins": []}
    matches = [p for p in data["plugins"] if p.get("name") == "ios-layout-kit"]
    if len(matches) > 1:
        raise ValueError("В каталоге несколько записей ios-layout-kit. Устраните дубликаты перед установкой")
    entry = {"name": "ios-layout-kit",
             "source": {"source": "local", "path": "./.codex/plugins/ios-layout-kit"},
             "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
             "category": "Productivity"}
    if matches:
        # Preserve unrelated metadata and deliberate policy choices.
        matches[0]["source"] = entry["source"]
    else:
        data["plugins"].append(entry)
    target.mkdir(parents=True, exist_ok=True)
    # Copy only distributed resources, never temporary state, tests or build products.
    for name in ("plugin.json", ".codex-plugin", ".claude-plugin", "skills", "rules",
                 "checklists", "hooks", "agents", "templates", "docs", "README.md", "scripts"):
        source = SOURCE / name
        if source.is_dir():
            shutil.copytree(source, target / name, dirs_exist_ok=True,
                            ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"))
        else:
            shutil.copy2(source, target / name)
    for profile in (target / "rules").glob("*.md"):
        if hashlib.sha256(profile.name.encode()).hexdigest() == RETIRED_PROFILE_NAME_SHA256 and profile.is_file():
            profile.unlink()
    # Remove retired distributed skill files while preserving user-added support files.
    retired = {
        "create-unit-test", "create-ui-test", "create-snapshot-test", "create-performance-test",
        "check-layout", "ui-layout", "create-docs", "update-docs", "create-test", "update-test",
        "create-screen", "update-screen", "add-component", "bug-fix", "code-review", "mentor",
    }
    performance = ("measurement.md", "evidence.md", "resources.md")
    support = {
        "create-performance-test": ["references/" + file for file in performance],
        "create-screen": ["intake.md"],
        "mentor": ["references/teaching-methods.md"],
        "create-test": ["references/unit.md", "references/ui.md", "references/snapshot.md",
                        *("references/performance/" + file for file in (*performance, "workflow.md"))],
    }
    for skill in (target / "skills").iterdir():
        name = skill.name
        if name not in retired and hashlib.sha256(name.encode()).hexdigest() != RETIRED_REVIEW_NAME_SHA256:
            continue
        if skill.is_symlink() or not skill.is_dir():
            continue
        directories = {skill}
        for relative in ["SKILL.md", "agents/openai.yaml", *support.get(name, [])]:
            resource = skill / relative
            parents = [skill / part for part in Path(relative).parents]
            if any(parent.is_symlink() for parent in parents):
                continue
            directories.update(parents)
            if resource.is_file() or resource.is_symlink():
                resource.unlink()
        for directory in sorted(directories, key=lambda path: len(path.parts), reverse=True):
            if directory.is_dir() and not any(directory.iterdir()):
                directory.rmdir()
    catalog.parent.mkdir(parents=True, exist_ok=True)
    if catalog.exists():
        shutil.copy2(catalog, catalog.with_suffix(".json.bak"))
    catalog.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    return target, catalog, data["name"]


def main():
    parser = RussianArgumentParser(description=__doc__, add_help=False,
                                  usage="%(prog)s [-h] [--home КАТАЛОГ]")
    parser.add_argument("-h", "--help", action="help", help="показать эту справку и выйти")
    parser._optionals.title = "Параметры"
    parser.add_argument("--home", type=Path, default=Path.home(),
                        metavar="КАТАЛОГ",
                        help="корень личного каталога плагинов; по умолчанию — домашняя папка")
    args = parser.parse_args()
    try:
        target, catalog, name = install(args.home.expanduser().resolve())
    except json.JSONDecodeError as error:
        print(f"Ошибка: некорректный JSON в каталоге плагинов "
              f"(строка {error.lineno}, столбец {error.colno}). Исправьте файл marketplace.json.",
              file=sys.stderr)
        return 1
    except OSError as error:
        reasons = {errno.EACCES: "нет доступа", errno.EPERM: "операция запрещена",
                   errno.ENOENT: "файл или папка не найдены", errno.ENOSPC: "недостаточно места",
                   errno.ENOTDIR: "ожидалась папка", errno.EISDIR: "ожидался файл",
                   errno.EROFS: "файловая система доступна только для чтения"}
        reason = reasons.get(error.errno, f"системная ошибка, код {error.errno}")
        path = f" ({error.filename})" if error.filename else ""
        print("Не удалось подготовить плагин: " + reason + path, file=sys.stderr)
        return 1
    except ValueError as error:
        print("Ошибка: " + str(error), file=sys.stderr)
        return 1
    print("Файлы плагина скопированы в: " + str(target))
    print("Локальный каталог плагинов обновлён: " + str(catalog))
    print("\nЧтобы завершить установку:")
    print("1. Перезапустите приложение ChatGPT.")
    print("2. Откройте каталог Plugins (Плагины) и выберите локальный источник " + name +
          " (для нового каталога — Personal Local).")
    print("3. Установите iOS Layout Kit и включите его, если доступен переключатель.")
    print("4. Проверьте определение локальных хуков и подтвердите доверие к ним в приложении.")
    print("5. Откройте новый локальный чат Codex/Work с вашим iOS-проектом и запустите $docs.")
    print("\nСкрипт подготовил файлы и каталог. Установка в приложении и доверие к хукам "
          "требуют действий выше.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
