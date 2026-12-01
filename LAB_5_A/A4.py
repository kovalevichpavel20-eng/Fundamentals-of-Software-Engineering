import os
from collections import Counter


def rle_decode(encoded_seq: str) -> str:
    decoded = []
    i = 0
    n = len(encoded_seq)
    while i < n:
        if encoded_seq[i].isdigit():
            count = int(encoded_seq[i])
            if i + 1 < n:
                decoded.append(encoded_seq[i + 1] * count)
                i += 2
            else:
                i += 1
        else:
            decoded.append(encoded_seq[i])
            i += 1
    return "".join(decoded)


def resolve_file_path(base_name: str, test_num: str) -> str:
    script_dir = os.path.dirname(os.path.abspath(__file__))
    cwd = os.getcwd()

    candidates = []
    if test_num:
        candidates.extend([
            f"{base_name}.{test_num}.txt",
            f"{base_name}.{test_num}",
            f"{base_name}{test_num}.txt",
            f"{base_name}{test_num}",
        ])
    candidates.append(f"{base_name}.txt")

    for directory in (script_dir, cwd):
        for filename in candidates:
            full_path = os.path.join(directory, filename)
            if os.path.isfile(full_path):
                return full_path

    default_name = f"{base_name}.{test_num}.txt" if test_num else f"{base_name}.txt"
    return os.path.join(script_dir, default_name)


def load_sequences(filename: str) -> list:
    proteins = []
    with open(filename, "r", encoding="utf-8") as f:
        for line in f:
            line = line.rstrip("\r\n")
            if not line:
                continue
            parts = line.split("\t")
            if len(parts) >= 3:
                proteins.append({
                    "protein": parts[0],
                    "organism": parts[1],
                    "sequence": rle_decode(parts[2])
                })
    return proteins


def find_protein(proteins: list, name: str):
    for item in proteins:
        if item["protein"] == name:
            return item
    return None


def operation_search(proteins: list, query_seq: str) -> list:
    decoded_query = rle_decode(query_seq)
    results = [f"search\t{decoded_query}"]
    found = False

    for item in proteins:
        if decoded_query in item["sequence"]:
            results.append(f"{item['organism']}\t{item['protein']}")
            found = True

    if not found:
        results.append("NOT FOUND")

    return results


def operation_diff(proteins: list, name1: str, name2: str) -> list:
    results = [f"diff\t{name1}\t{name2}", "amino-acids difference:"]
    p1 = find_protein(proteins, name1)
    p2 = find_protein(proteins, name2)

    missing = []
    if p1 is None:
        missing.append(name1)
    if p2 is None:
        missing.append(name2)

    if missing:
        results.append(f"MISSING: {', '.join(missing)}")
        return results

    seq1 = p1["sequence"]
    seq2 = p2["sequence"]
    min_len = min(len(seq1), len(seq2))
    diff_count = abs(len(seq1) - len(seq2))

    for i in range(min_len):
        if seq1[i] != seq2[i]:
            diff_count += 1

    results.append(str(diff_count))
    return results


def operation_mode(proteins: list, name: str) -> list:
    results = [f"mode\t{name}", "amino-acid occurs:"]
    p = find_protein(proteins, name)

    if p is None:
        results.append(f"MISSING: {name}")
        return results

    seq = p["sequence"]
    if not seq:
        results.append("0")
        return results

    counts = Counter(seq)
    best_acid, best_count = min(counts.items(), key=lambda x: (-x[1], x[0]))
    results.append(f"{best_acid}\t\t{best_count}")
    return results


def main():
    test_num = "2"
    student_name = "Ковалевич Павел"

    sequences_path = resolve_file_path("sequences", test_num)
    commands_path = resolve_file_path("commands", test_num)

    script_dir = os.path.dirname(os.path.abspath(__file__))
    output_name = f"genedata.{test_num}.txt" if test_num else "genedata.txt"
    output_path = os.path.join(script_dir, output_name)

    proteins = load_sequences(sequences_path)

    output_lines = [
        student_name,
        "Генетический поиск"
    ]

    with open(commands_path, "r", encoding="utf-8") as f:
        op_index = 1
        for line in f:
            line = line.rstrip("\r\n")
            if not line:
                continue

            parts = line.split("\t")
            cmd = parts[0]
            op_number = f"{op_index:03d}"

            if cmd == "search" and len(parts) >= 2:
                op_output = operation_search(proteins, parts[1])
            elif cmd == "diff" and len(parts) >= 3:
                op_output = operation_diff(proteins, parts[1], parts[2])
            elif cmd == "mode" and len(parts) >= 2:
                op_output = operation_mode(proteins, parts[1])
            else:
                continue

            op_output[0] = f"{op_number}   {op_output[0]}"
            output_lines.extend(op_output)
            output_lines.append("-" * 74)
            op_index += 1

    with open(output_path, "w", encoding="utf-8") as out:
        out.write("\n".join(output_lines) + "\n")

    print(f"Готово! Результат сохранён в файл: {output_path}")


if __name__ == "__main__":
    main()
