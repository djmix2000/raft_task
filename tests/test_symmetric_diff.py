# tests/test_symmetric_diff.py
import pytest
import tempfile
from src.symmetric_diff import SymmetricDiff


@pytest.fixture
def temp_file_factory():
    """Фикстура для создания временных файлов с заданным содержимым."""
    files = []

    def _make_file(lines):
        f = tempfile.NamedTemporaryFile(mode='w+', encoding='utf-8', delete=False)
        f.write("\n".join(lines) + "\n")
        f.flush()
        files.append(f)
        return f

    yield _make_file

    for f in files:
        try:
            f.close()
            import os
            os.unlink(f.name)
        except Exception:
            pass


@pytest.fixture
def temp_output_file_factory():
    """Фикстура для создания временного файла для вывода."""
    files = []

    def _make_output():
        f = tempfile.NamedTemporaryFile(mode='w+', encoding='utf-8', delete=False)
        files.append(f)
        return f

    yield _make_output

    for f in files:
        try:
            f.close()
            import os
            os.unlink(f.name)
        except Exception:
            pass


def read_file_lines(f):
    """Считывает все строки из файла без символа переноса строки."""
    f.seek(0)
    return f.read().splitlines()


def test_basic_diff(temp_file_factory, temp_output_file_factory):
    """Тест базового случая с пересечением строк."""
    file1 = temp_file_factory(["apple", "banana", "cherry"])
    file2 = temp_file_factory(["banana", "date"])

    out_first = temp_output_file_factory()
    out_second = temp_output_file_factory()

    with open(file1.name, 'r', encoding='utf-8') as f1, \
         open(file2.name, 'r', encoding='utf-8') as f2, \
         open(out_first.name, 'w+', encoding='utf-8') as o1, \
         open(out_second.name, 'w+', encoding='utf-8') as o2:
        diff = SymmetricDiff(f1, f2, o1, o2)
        diff.run()

    with open(out_first.name, 'r', encoding='utf-8') as o1, \
         open(out_second.name, 'r', encoding='utf-8') as o2:
        assert read_file_lines(o1) == ["apple", "cherry"]
        assert read_file_lines(o2) == ["date"]


def test_with_duplicates(temp_file_factory, temp_output_file_factory):
    """Проверка, что дубликаты корректно пропускаются."""
    file1 = temp_file_factory(["apple", "apple", "banana"])
    file2 = temp_file_factory(["banana", "banana", "cherry"])

    out_first = temp_output_file_factory()
    out_second = temp_output_file_factory()

    with open(file1.name, 'r', encoding='utf-8') as f1, \
         open(file2.name, 'r', encoding='utf-8') as f2, \
         open(out_first.name, 'w+', encoding='utf-8') as o1, \
         open(out_second.name, 'w+', encoding='utf-8') as o2:
        diff = SymmetricDiff(f1, f2, o1, o2)
        diff.run()

    with open(out_first.name, 'r', encoding='utf-8') as o1, \
         open(out_second.name, 'r', encoding='utf-8') as o2:
        assert read_file_lines(o1) == ["apple"]
        assert read_file_lines(o2) == ["cherry"]


def test_empty_files(temp_file_factory, temp_output_file_factory):
    """Проверка пустых файлов."""
    file1 = temp_file_factory([])
    file2 = temp_file_factory([])

    out_first = temp_output_file_factory()
    out_second = temp_output_file_factory()

    with open(file1.name, 'r', encoding='utf-8') as f1, \
         open(file2.name, 'r', encoding='utf-8') as f2, \
         open(out_first.name, 'w+', encoding='utf-8') as o1, \
         open(out_second.name, 'w+', encoding='utf-8') as o2:
        diff = SymmetricDiff(f1, f2, o1, o2)
        diff.run()

    with open(out_first.name, 'r', encoding='utf-8') as o1, \
         open(out_second.name, 'r', encoding='utf-8') as o2:
        assert read_file_lines(o1) == []
        assert read_file_lines(o2) == []


def test_all_in_first_file(temp_file_factory, temp_output_file_factory):
    """Проверка случая, когда все строки только в первом файле."""
    file1 = temp_file_factory(["apple", "banana"])
    file2 = temp_file_factory([])

    out_first = temp_output_file_factory()
    out_second = temp_output_file_factory()

    with open(file1.name, 'r', encoding='utf-8') as f1, \
         open(file2.name, 'r', encoding='utf-8') as f2, \
         open(out_first.name, 'w+', encoding='utf-8') as o1, \
         open(out_second.name, 'w+', encoding='utf-8') as o2:
        diff = SymmetricDiff(f1, f2, o1, o2)
        diff.run()

    with open(out_first.name, 'r', encoding='utf-8') as o1, \
         open(out_second.name, 'r', encoding='utf-8') as o2:
        assert read_file_lines(o1) == ["apple", "banana"]
        assert read_file_lines(o2) == [""]


def test_all_in_second_file(temp_file_factory, temp_output_file_factory):
    """Проверка случая, когда все строки только во втором файле."""
    file1 = temp_file_factory([])
    file2 = temp_file_factory(["apple", "banana"])

    out_first = temp_output_file_factory()
    out_second = temp_output_file_factory()

    with open(file1.name, 'r', encoding='utf-8') as f1, \
         open(file2.name, 'r', encoding='utf-8') as f2, \
         open(out_first.name, 'w+', encoding='utf-8') as o1, \
         open(out_second.name, 'w+', encoding='utf-8') as o2:
        diff = SymmetricDiff(f1, f2, o1, o2)
        diff.run()

    with open(out_first.name, 'r', encoding='utf-8') as o1, \
         open(out_second.name, 'r', encoding='utf-8') as o2:
        assert read_file_lines(o1) == [""]
        assert read_file_lines(o2) == ["apple", "banana"]


def test_critical_duplicate_bug(temp_file_factory, temp_output_file_factory):
    """КРИТИЧЕСКИЙ ТЕСТ: file1 заканчивается раньше, чем все дубликаты в file2."""
    file1 = temp_file_factory(["apple", "banana", "banana"])
    file2 = temp_file_factory(["banana", "banana", "banana", "cherry"])

    out_first = temp_output_file_factory()
    out_second = temp_output_file_factory()

    with open(file1.name, 'r', encoding='utf-8') as f1, \
         open(file2.name, 'r', encoding='utf-8') as f2, \
         open(out_first.name, 'w+', encoding='utf-8') as o1, \
         open(out_second.name, 'w+', encoding='utf-8') as o2:
        diff = SymmetricDiff(f1, f2, o1, o2)
        diff.run()

    with open(out_first.name, 'r', encoding='utf-8') as o1, \
         open(out_second.name, 'r', encoding='utf-8') as o2:
        assert read_file_lines(o1) == ["apple"]
        assert read_file_lines(o2) == ["cherry"]