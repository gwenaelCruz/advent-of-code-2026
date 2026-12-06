import os

def main() -> void:
    ids = {}
    with (open( os.path.dirname(__file__) + "/input.txt", "r") as input):
        lines = input.readlines()
        for line in lines:
            if line.strip() not in ids:
                ids[line.strip()] = 0
            ids[line.strip()] += 1
    count = 0
    total = 1
    for id in sorted(ids.items(), key=lambda item: item[1], reverse = True):
        count += 1
        total = total * int(id[0])
        if count == 3:
            break
    print(total)

main()
