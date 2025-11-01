import sys


class SymmetricDiff:
    """
    Класс для нахождения симметрической разности между
    двумя лексикографически отсортированными источниками текстовых строк.
    """

    def __init__(self, file1, file2, out_first=sys.stdout, out_second=sys.stderr):
        self.file1 = file1
        self.file2 = file2
        self.out_first = out_first
        self.out_second = out_second

    def _read_next(self, f):
        """Читает следующую строку без перевода строки; возвращает None, если EOF."""
        line = f.readline()
        return line.rstrip("\n") if line else None

    def _skip_duplicates(self, f, current):
        """Пропускает все дубликаты текущей строки."""
        line = current
        while line == current:
            line = self._read_next(f)
        return line

    def run(self):
        a = self._read_next(self.file1)
        b = self._read_next(self.file2)

        while a is not None and b is not None:
            if a == b:
                cur = a
                a = self._skip_duplicates(self.file1, cur)
                b = self._skip_duplicates(self.file2, cur)
            elif a < b:
                print(a, file=self.out_first)
                a = self._skip_duplicates(self.file1, a)
            else:
                print(b, file=self.out_second)
                b = self._skip_duplicates(self.file2, b)

        while a is not None:
            print(a, file=self.out_first)
            a = self._skip_duplicates(self.file1, a)

        while b is not None:
            print(b, file=self.out_second)
            b = self._skip_duplicates(self.file2, b)
