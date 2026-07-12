import sys
import re
import ast  # Для проверки Python-кода
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QTextEdit, QPushButton, QLabel, QMessageBox

# Сложности алгоритмов:
# — Константная — O(1)
# — Линейная — O(n)
# — Логарифмическая — O(log n)
# — Линеарифметическая (линейно-логарифмическая) — O(n log n)
# — Полиномиальная — O(n^A), где A > 2 (глубина вложенности циклов)

def analyze_complexity(code_text):
    # Проверяем наличие сортировки
    if re.search(r"\bsorted\b|\.sort\(", code_text):
        return "O(n log n)"

    # Проверяем двоичный поиск или использование логарифма
    if re.search(r"\bmath\.log\b|log\(|binary_search", code_text, flags=re.IGNORECASE):
        return "O(log n)"

    # Подсчитываем циклы и измеряем глубину вложенности
    loops = re.findall(r"^\s*(for|while)\b", code_text, flags=re.MULTILINE)
    if loops:
        lines = code_text.splitlines()
        stack = []
        max_depth = 0
        for line in lines:
            indent = len(line) - len(line.lstrip())
            if re.match(r"\s*(for|while)\b", line):
                stack.append(indent)
                max_depth = max(max_depth, len(stack))
            while stack and indent <= stack[-1] and not re.match(r"\s*(for|while)\b", line):
                stack.pop()
        if max_depth == 1:
            return "O(n)"
        elif max_depth >= 2:
            return f"O(n^{max_depth})"

    # По умолчанию считаем константной
    return "O(1)"

class ComplexityAnalyzerApp(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Анализ сложности алгоритма")
        self.resize(600, 400)

        layout = QVBoxLayout()

        self.code_input = QTextEdit()
        self.code_input.setPlaceholderText("Вставьте код на Python для анализа...")
        layout.addWidget(self.code_input)

        self.analyze_button = QPushButton("Анализировать")
        self.analyze_button.clicked.connect(self.on_analyze)
        layout.addWidget(self.analyze_button)

        self.result_label = QLabel("Результат: ")
        layout.addWidget(self.result_label)

        self.setLayout(layout)

    def on_analyze(self):
        code_text = self.code_input.toPlainText()

        # Проверяем, введён ли корректный Python-код
        try:
            ast.parse(code_text)
        except SyntaxError as e:
            # Показываем сообщение об ошибке
            QMessageBox.warning(self, "Ошибка синтаксиса", 
                                f"Введён некорректный Python-код:\n{e}")
            self.result_label.setText("Результат: Ошибка синтаксиса")
            return

        # Если всё в порядке, анализируем сложность
        complexity = analyze_complexity(code_text)
        self.result_label.setText(f"Результат: {complexity}")

if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = ComplexityAnalyzerApp()
    window.show()
    sys.exit(app.exec_())
