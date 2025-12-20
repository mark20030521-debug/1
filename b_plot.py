import matplotlib.pyplot as A
import numpy as np
from matplotlib.ticker import FormatStrFormatter
def b(file_name):
    with open(file_name, "r", encoding="utf-8") as file:
        lines = file.readlines()

    subject = lines[0].split()
    name = []
    score = []

    for i in range(1, len(lines)):
        parts = lines[i].split()
        name.append(parts[0])
        # Convert scores to integers
        score.append([int(s) for s in parts[1:]])

    return subject, name, score
subject, name, score = b("b_file.txt")

for i in range(len(name)):
    A.plot(subject, score[i], marker='o', linestyle='-', label=name[i])

A.xlabel("Subjects")
A.ylabel("Scores")
A.title("Student Scores by Subject")
A.legend()
A.grid(True)
A.gca().yaxis.set_major_formatter(FormatStrFormatter('%.2f'))
A.savefig("scores_plot.png")
