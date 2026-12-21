"""Запуск тестов всех заданий из каталога practicum/."""

import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent


def iter_test_dirs():
    for tests_dir in sorted(ROOT.glob("practicum/*/tests")):
        if tests_dir.is_dir():
            yield tests_dir


def main():
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    test_dirs = list(iter_test_dirs())
    if not test_dirs:
        print("Тесты не найдены.")
        return 1
    for tests_dir in test_dirs:
        suite.addTests(loader.discover(str(tests_dir), pattern="test_*.py"))
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    sys.exit(main())
