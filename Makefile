.PHONY: help run test clean

help:
	@echo "Доступные команды:"
	@echo "  make run file1=file1.txt file2=file2.txt    — запустить утилиту"
	@echo "  make test                                  — запустить тесты"
	@echo "  make clean                                 — удалить результаты"

run:
	@if [ -z "$(file1)" ] || [ -z "$(file2)" ]; then \
		echo "Ошибка: укажите file1 и file2"; \
		echo "Пример: make run file1=file1.txt file2=file2.txt"; \
		exit 1; \
	fi
	poetry run python src/main.py $(file1) $(file2) -o1 only1.txt -o2 only2.txt
	@echo "Готово! Результаты:"
	@echo "  only1.txt — только в $(file1)"
	@echo "  only2.txt — только в $(file2)"

test:
	poetry run pytest

clean:
	rm -f only1.txt only2.txt
	@echo "Очищено: only1.txt, only2.txt"