import os

def get_total_from_ids(ids: dict[str, int], reverse=True) -> int:
    count = 0
    total = 1
    for id in sorted(ids.items(), key=lambda item: item[1], reverse=reverse):
        count += 1
        total = total * int(id[0])
        if count == 3:
            break
    return total

def main() -> None:
    ids = {}
    with open(os.path.dirname(__file__) + "/input.txt", "r") as input:
        for line in input:
            id = line.strip()
            if id not in ids:
                ids[id] = 0
            ids[id] += 1
    print(f"Most common : {str(get_total_from_ids(ids))}")
    print(f"Less common : {str(get_total_from_ids(ids, False))}")

main()
