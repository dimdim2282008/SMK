#!/usr/bin/env python3
"""Учебный список задач: хранение в текстовом файле, по строке на задачу."""
import sys

DEFAULT_FILE = "tasks.txt"


def add_task(text, path=DEFAULT_FILE):
    text = text.strip()
    if not text:
        raise ValueError("пустая задача")
    with open(path, "a", encoding="utf-8") as f:
        f.write(text + "\n")


def list_tasks(path=DEFAULT_FILE):
    try:
        with open(path, encoding="utf-8") as f:
            return [line.rstrip("\n") for line in f if line.strip()]
    except FileNotFoundError:
        return []


def main(argv):
    if len(argv) >= 3 and argv[1] == "add":
        add_task(" ".join(argv[2:]))
    elif len(argv) == 2 and argv[1] == "list":
        for i, t in enumerate(list_tasks(), 1):
            print(f"{i}. {t}")
    else:
        print("Использование: tasks.py add <текст> | list")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
