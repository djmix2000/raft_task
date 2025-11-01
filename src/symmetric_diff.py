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
        line1 = self._read_next(self.file1)
        line2 = self._read_next(self.file2)

        while line1 is not None and line2 is not None:
            if line1 == line2:
                current_line = line1
                line1 = self._skip_duplicates(self.file1, current_line)
                line2 = self._skip_duplicates(self.file2, current_line)
            elif line1 < line2:
                print(line1, file=self.out_first)
                line1 = self._skip_duplicates(self.file1, line1)
            else:
                print(line2, file=self.out_second)
                line2 = self._skip_duplicates(self.file2, line2)

        while line1 is not None:
            print(line1, file=self.out_first)
            line1 = self._skip_duplicates(self.file1, line1)

        while line2 is not None:
            print(line2, file=self.out_second)
            line2 = self._skip_duplicates(self.file2, line2)
