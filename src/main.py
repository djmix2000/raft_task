import argparse
import sys

from symmetric_diff import SymmetricDiff


def parse_args():
    parser = argparse.ArgumentParser(
        description=(
            "Находит симметрическую разность между двумя лексикографически "
            "отсортированными источниками текстовых строк."
        )
    )

    parser.add_argument(
        "file1",
        type=argparse.FileType("r", encoding="utf-8"),
        help="Первый источник (лексикографически отсортированный)",
    )
    parser.add_argument(
        "file2",
        type=argparse.FileType("r", encoding="utf-8"),
        help="Второй источник (лексикографически отсортированный)",
    )
    parser.add_argument(
        "-o1",
        "--out-first",
        metavar="FILE",
        type=argparse.FileType("w", encoding="utf-8"),
        help="Файл для строк, присутствующих только в первом источнике (по умолчанию stdout)",
    )
    parser.add_argument(
        "-o2",
        "--out-second",
        metavar="FILE",
        type=argparse.FileType("w", encoding="utf-8"),
        help="Файл для строк, присутствующих только во втором источнике (по умолчанию stderr)",
    )

    return parser.parse_args()


def main():
    args = parse_args()

    out_first = args.out_first or sys.stdout
    out_second = args.out_second or sys.stderr

    # Контекстный менеджер аккуратно закрывает все файлы
    with args.file1 as f1, args.file2 as f2, out_first, out_second:
        diff = SymmetricDiff(f1, f2, out_first, out_second)
        diff.run()


if __name__ == "__main__":
    main()
