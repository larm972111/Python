import re

input_file = "unchecked_answers.md"
output_file = "domande_numerate.md"

start_number = 166

with open(input_file, "r", encoding="utf-8") as f:
    lines = f.readlines()

current_number = start_number
output_lines = []

for line in lines:
    match = re.match(r"^(###) ([^\d].+)$", line)  
    if match:
        line = f"{match.group(1)} {current_number} {match.group(2)}\n"
        current_number += 1
    output_lines.append(line)


with open(output_file, "w", encoding="utf-8") as f:
    f.writelines(output_lines)
