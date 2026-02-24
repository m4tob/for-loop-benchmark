import re
import os
import matplotlib
matplotlib.use("Agg")  # modo sem interface gráfica
import matplotlib.pyplot as plt
from collections import defaultdict

LOG_FILE = "/data/benchmark.log"
OUTPUT_DIR = "/data"

data = defaultdict(lambda: defaultdict(dict))

pattern = re.compile(
    r'^\s*(python|java|node)\s*\|\s*n:\s*(\d+),\s*loop:\s*(\d+).*time:\s*(\d+)\s*ms',
    re.IGNORECASE
)

with open(LOG_FILE, "r", encoding="utf-8") as f:
    for line in f:
        match = pattern.search(line)
        if match:
            language = match.group(1).capitalize()
            n = int(match.group(2))
            loop = f"Loop {match.group(3)}"
            time_ms = int(match.group(4))

            data[language][loop][n] = time_ms

loop_labels = {
    "Loop 1": "Loop 1 - Soma",
    "Loop 2": "Loop 2 - I/O",
    "Loop 3": "Loop 3 - Delay"
}

def print_markdown_tables(data):
    loop_labels = {
        "Loop 1": "Loop 1 (soma)",
        "Loop 2": "Loop 2 (i/o)",
        "Loop 3": "Loop 3 (delay)"
    }

    for language in sorted(data.keys()):
        print(f"\n### {language}\n")

        # Descobrir todos os n disponíveis
        all_iterations = set()
        for loop in data[language]:
            all_iterations.update(data[language][loop].keys())

        iterations = sorted(all_iterations)

        # Cabeçalho
        header = "| n |"
        separator = "|---|"

        loops_sorted = sorted(data[language].keys())

        for loop in loops_sorted:
            header += f" {loop_labels.get(loop, loop)} |"
            separator += "---|"

        print(header)
        print(separator)

        # Linhas
        for n in iterations:
            row = f"| {n} |"
            for loop in loops_sorted:
                value = data[language][loop].get(n, "")
                row += f" {value} |"
            print(row)

def plot_language(language):
    if language not in data:
        print(f"Sem dados para {language}")
        return

    plt.figure()

    for loop_key in sorted(data[language].keys()):
        iterations = sorted(data[language][loop_key].keys())
        times = [data[language][loop_key][i] for i in iterations]

        plt.plot(iterations, times, label=loop_labels.get(loop_key, loop_key))

    plt.xlabel("Iterações (n)")
    plt.ylabel("Tempo (ms)")
    plt.title(f"{language} - Comparação dos Loops")
    plt.legend()
    plt.grid(True)

    output_file = os.path.join(OUTPUT_DIR, f"{language.lower()}_loops.png")
    plt.savefig(output_file)
    plt.close()

    print(f"Gerado: {output_file}")


for lang in ["Python", "Java", "Node"]:
    plot_language(lang)
print_markdown_tables(data)