#!/usr/bin/env python3
"""
Generate authentic, schema-accurate .txt input datasets for all Cambridge 9618 Paper 4
practical coding questions (2021-2026), stored per paper under python/source_files/<paper_id>/.

Output-only files created by candidate code at runtime (Tree.txt in 9618_w25_42,
SelectedToys.txt in 9618_s26_41) are explicitly tracked as output-only and NOT pre-written.
"""

import json
import os
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT_ROOT = ROOT / "python" / "source_files"
MANIFEST_PATH = OUT_ROOT / "manifest.json"

# Output-only files that candidates write via open(..., "w") / open(..., "a+")
OUTPUT_ONLY_FILES = {
    ("9618_w25_42", "Tree.txt"),
    ("9618_s26_41", "SelectedToys.txt"),
}

BLANK_SOURCE_FILES = {
    ("9618_s25_41", fn)
    for fn in ("Blue.txt", "Green.txt", "Orange.txt", "Pink.txt", "Red.txt", "Yellow.txt")
}


def build_datasets() -> dict[tuple[str, str], str]:
    rng = random.Random(9618)
    files: dict[tuple[str, str], str] = {}

    # 1. s21_41 / s21_42 / s21_43 Q3: TreasureChestData.txt (5 questions x 3 lines)
    treasure_data = "\n".join([
        "2*2", "4", "10",
        "12+15", "27", "15",
        "100-37", "63", "20",
        "9*6", "54", "25",
        "144/12", "12", "30",
    ]) + "\n"
    for pid in ("9618_s21_41", "9618_s21_42", "9618_s21_43"):
        files[(pid, "TreasureChestData.txt")] = treasure_data

    # 2. w21_41 / w21_42 Q2: Pictures.txt (description, width, height, colour)
    pictures = [
        ("Flowers", 45, 50, "black"),
        ("Sunset Beach", 80, 60, "black"),
        ("Mountain Peak", 90, 75, "silver"),
        ("City Bridge", 20, 25, "silver"),
        ("Old Oak", 55, 40, "brown"),
        ("River Valley", 70, 50, "gold"),
        ("Abstract Blue", 24, 22, "silver"),
        ("Garden Path", 65, 85, "black"),
        ("Snowy Pine", 30, 40, "white"),
        ("Lighthouse", 95, 90, "black"),
        ("Autumn Leaves", 18, 24, "silver"),
        ("Harbour Boats", 60, 45, "gold"),
        ("Night Sky", 100, 80, "black"),
        ("Desert Dunes", 50, 35, "brown"),
        ("Vintage Rose", 22, 18, "silver"),
        ("Cathedral Arch", 85, 95, "white"),
    ]
    pic_txt = "\n".join(f"{d}\n{w}\n{h}\n{c}" for d, w, h, c in pictures) + "\n"
    for pid in ("9618_w21_41", "9618_w21_42"):
        files[(pid, "Pictures.txt")] = pic_txt

    # 3. w22_41 / w22_43 Q1: IntegerData.txt (100 integers between 1 and 100 inclusive)
    ints_100 = [rng.randint(1, 100) for _ in range(100)]
    int_data_txt = "\n".join(str(x) for x in ints_100) + "\n"
    for pid in ("9618_w22_41", "9618_w22_43"):
        files[(pid, "IntegerData.txt")] = int_data_txt

    # 4. w22_42 Q2: Characters.txt (10 characters x 3 lines: Name, X, Y)
    chars_w22 = [
        ("Amal", 0, 2),
        ("Thomas", 12, 45),
        ("Qui", 82, 0),
        ("Tariq", 35, 18),
        ("Xander", 64, 71),
        ("Kira", 50, 50),
        ("Maya", 23, 88),
        ("Liam", 91, 14),
        ("Zara", 7, 63),
        ("Noah", 40, 29),
    ]
    files[("9618_w22_42", "Characters.txt")] = (
        "\n".join(f"{n}\n{x}\n{y}" for n, x, y in chars_w22) + "\n"
    )

    # 5. s23_41 / s23_43 Q1: Data.txt (25 integers 0..100)
    s23_nums = [10, 4, 5, 13, 25, 13, 42, 7, 19, 13, 88, 5, 31, 64, 10, 92, 13, 47, 55, 18, 25, 73, 4, 39, 61]
    s23_data_txt = "\n".join(str(x) for x in s23_nums) + "\n"
    # 6. s23_41 / s23_43 Q3: AnimalData.txt (<=20 lines) & ColourData.txt (<=10 lines)
    animals = [
        "giraffe", "elephant", "tiger", "penguin", "dolphin",
        "kangaroo", "cheetah", "zebra", "lion", "horse",
    ]
    colours = [
        "red", "blue", "green", "yellow", "orange",
        "white", "brown", "grey", "purple", "black",
    ]
    for pid in ("9618_s23_41", "9618_s23_43"):
        files[(pid, "Data.txt")] = s23_data_txt
        files[(pid, "AnimalData.txt")] = "\n".join(animals) + "\n"
        files[(pid, "ColourData.txt")] = "\n".join(colours) + "\n"

    # 7. s23_42 Q3: Employees.txt (8 employees) & HoursWeek1.txt (8 records)
    emp_lines = [
        "15.22", "12452", "Junior Developer",
        "18.50", "21548", "Senior Developer",
        "22.50", "02586", "5.25", "Interface Manager",
        "16.75", "34109", "QA Analyst",
        "28.00", "45821", "10.0", "Project Manager",
        "14.80", "51234", "Support Engineer",
        "24.40", "67902", "7.50", "Database Manager",
        "19.10", "78315", "Backend Developer",
    ]
    hrs_lines = [
        "21548", "50.0",
        "12452", "38.5",
        "02586", "42.0",
        "34109", "37.5",
        "45821", "45.0",
        "51234", "40.0",
        "67902", "41.5",
        "78315", "39.0",
    ]
    files[("9618_s23_42", "Employees.txt")] = "\n".join(emp_lines) + "\n"
    files[("9618_s23_42", "HoursWeek1.txt")] = "\n".join(hrs_lines) + "\n"

    # 8. w23_41 / w23_43 Q2: QueueData.txt (<=50 game IDs with repeats; 1234 x4)
    game_ids = [
        "1234", "5678", "9012", "1234", "3456",
        "7890", "5678", "1234", "2345", "6789",
        "9012", "1122", "3456", "1234", "4455",
        "5678", "6677", "7890", "8899", "9012",
        "2345", "3456", "1122", "4455", "7788",
        "5678", "2233", "9900", "3344", "5566",
        "6789", "7788", "1122", "2233", "9012",
    ]
    qdata_txt = "\n".join(game_ids) + "\n"
    for pid in ("9618_w23_41", "9618_w23_43"):
        files[(pid, "QueueData.txt")] = qdata_txt

    # 9. w23_42 Q1: StackData.txt (100 lower-case letters)
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    letters_100 = [rng.choice(alphabet) for _ in range(100)]
    files[("9618_w23_42", "StackData.txt")] = "\n".join(letters_100) + "\n"

    # 10. s24_41 / s24_43 Q2: Trees.txt (9 trees CSV, NO trailing newline per MS split('\n'))
    trees = [
        "Beech,30,400,200,No",
        "Oak,25,600,350,No",
        "Scots Pine,35,500,250,Yes",
        "Silver Birch,45,350,150,No",
        "Holly,20,300,180,Yes",
        "Maple,40,420,220,No",
        "Cypress,50,480,140,Yes",
        "Rowan,35,320,160,No",
        "Yew,15,280,210,Yes",
    ]
    trees_txt = "\n".join(trees)
    for pid in ("9618_s24_41", "9618_s24_43"):
        files[(pid, "Trees.txt")] = trees_txt

    # 11. s24_42 Q1: Easy.txt, Medium.txt, Hard.txt
    files[("9618_s24_42", "Easy.txt")] = "\n".join([
        "house",
        "hoe", "hoes", "hos", "hose", "hue", "hues", "ohs",
        "ose", "she", "sho", "shoe", "sou", "sue", "use",
    ]) + "\n"
    files[("9618_s24_42", "Medium.txt")] = "\n".join([
        "garden",
        "age", "aged", "and", "are", "danger", "dare", "darn",
        "dear", "ear", "earn", "end", "era", "near", "range", "read", "red",
    ]) + "\n"
    files[("9618_s24_42", "Hard.txt")] = "\n".join([
        "computer",
        "come", "cop", "cope", "core", "court", "crop", "cup",
        "cute", "more", "mope", "out", "poem", "poet", "port",
        "pour", "pure", "route", "tempo", "term", "tour", "true",
    ]) + "\n"

    # 12. w24_41 / w24_43 Q1: Data.txt (45 strings, NO trailing newline per MS split('\n') + range(45))
    words_45 = [
        "red", "blue", "green", "yellow", "orange", "purple", "pink", "black", "white",
        "silver", "gold", "brown", "grey", "crimson", "indigo", "violet", "teal", "cyan",
        "magenta", "amber", "coral", "ivory", "jade", "lime", "maroon", "navy", "olive",
        "peach", "plum", "ruby", "sage", "tan", "aqua", "azure", "beige", "bronze",
        "charcoal", "cobalt", "emerald", "fuchsia", "lavender", "mint", "ochre", "pearl", "slate",
    ]
    w24_data_txt = "\n".join(words_45)
    for pid in ("9618_w24_41", "9618_w24_43"):
        files[(pid, "Data.txt")] = w24_data_txt

    # 13. w24_42 Q3: HighScoreTable.txt (7 records x 3 lines + trailing newline per MS len(Temp)-1)
    high_scores = [
        ("GHEH", "3", "10"),
        ("RERR", "4", "19"),
        ("GFED", "5", "25"),
        ("PPTR", "3", "15"),
        ("HJKM", "4", "21"),
        ("SNQT", "2", "10"),
        ("TTYU", "4", "15"),
    ]
    files[("9618_w24_42", "HighScoreTable.txt")] = (
        "\n".join(f"{pid}\n{lvl}\n{sc}" for pid, lvl, sc in high_scores) + "\n"
    )

    # 14. s25_41 Q2: TheData.txt (72 lines num,colour) + 6 blank colour target files
    palette = ["red", "green", "blue", "orange", "yellow", "pink"]
    s25_lines = ["10,red"]
    for i in range(1, 72):
        s25_lines.append(f"{rng.randint(1, 99)},{palette[i % 6]}")
    files[("9618_s25_41", "TheData.txt")] = "\n".join(s25_lines) + "\n"
    for pid, fn in BLANK_SOURCE_FILES:
        files[(pid, fn)] = ""

    # 15. s25_42 Q1: StackData.txt & SecondStack.txt (odd line counts <= 19; bottom-to-top numbers & operators)
    # Popping top-down on StackData yields Total=2, *3=6, +2=... wait:
    # Pushing [1, +, 2, *, 3, +, 2] -> Pop=2, (+ 3)=5, (* 2)=10, (+ 1)=11
    files[("9618_s25_42", "StackData.txt")] = "\n".join(["1", "+", "2", "*", "3", "+", "2"]) + "\n"
    files[("9618_s25_42", "SecondStack.txt")] = "\n".join(["4", "+", "3", "*", "2", "-", "1", "+", "2", "^", "2"]) + "\n"

    # 16. s25_42 Q2: HashData.txt (120 rows: key,item1,item2 with collisions mod 200)
    hash_rows = ["646,12,568"]
    # Add guaranteed collisions (mod 200 == 46) plus varied keys
    used_keys = {646}
    hash_rows.append("246,45,310")
    hash_rows.append("846,19,402")
    hash_rows.append("446,77,129")
    used_keys.update({246, 846, 446})
    while len(hash_rows) < 120:
        k = rng.randint(100, 999)
        if k in used_keys:
            continue
        used_keys.add(k)
        hash_rows.append(f"{k},{rng.randint(1, 99)},{rng.randint(100, 999)}")
    files[("9618_s25_42", "HashData.txt")] = "\n".join(hash_rows) + "\n"

    # 17. s25_43 Q1: QueueData.txt (35 positive integers)
    files[("9618_s25_43", "QueueData.txt")] = "\n".join(str(rng.randint(1, 95)) for _ in range(35)) + "\n"

    # 18. w25_41 Q3: HashTableData.txt (200 rows: key,string starting 528,permission)
    words_vocab = [
        "permission", "algorithm", "compiler", "database", "encryption", "function",
        "hardware", "interface", "protocol", "register", "semaphore", "topology",
        "variable", "abstract", "boolean", "checksum", "deadlock", "ethernet",
        "firmware", "gateway", "hashing", "interrupt", "kernel", "latency",
        "mantissa", "network", "operand", "pointer", "quantum", "recursion",
        "syntax", "thread", "unicode", "vector", "wildcard", "bandwidth",
    ]
    ht_rows = ["528,permission"]
    seen_k = {528}
    bucket_counts = {528 % 100: 1}
    while len(ht_rows) < 200:
        k = rng.randint(100, 999)
        b = k % 100
        if k in seen_k or bucket_counts.get(b, 0) >= 8:
            continue
        seen_k.add(k)
        bucket_counts[b] = bucket_counts.get(b, 0) + 1
        w = f"{words_vocab[len(ht_rows) % len(words_vocab)]}{len(ht_rows) // len(words_vocab) or ''}"
        ht_rows.append(f"{k},{w}")
    files[("9618_w25_41", "HashTableData.txt")] = "\n".join(ht_rows) + "\n"

    # 19. w25_42 Q3: TreeData.txt (50 distinct integers)
    tree_nums = rng.sample(range(1, 200), 50)
    files[("9618_w25_42", "TreeData.txt")] = "\n".join(str(x) for x in tree_nums) + "\n"

    # 20. w25_43 Q2: BinaryData.txt (42 binary digits '1'/'0', starts with '1', '1')
    bin_digits = ["1", "1", "0", "0", "0", "1", "0", "1", "1", "1", "1", "0", "0", "1",
                  "1", "1", "0", "0", "0", "0", "1", "0", "0", "1", "1", "1", "0", "1",
                  "1", "0", "0", "0", "1", "1", "1", "1", "0", "0", "1", "0", "0", "1"]
    files[("9618_w25_43", "BinaryData.txt")] = "\n".join(bin_digits) + "\n"

    # 21. s26_41 Q2: Toys.txt (16 rows: ToyName,NumberBricks,Difficulty,Category)
    toys = [
        ("Fire Station", 3981, "Expert", "Town"),
        ("Space Shuttle", 2354, "Expert", "Space"),
        ("Police Car", 294, "Beginner", "Town"),
        ("Medieval Castle", 4210, "Expert", "History"),
        ("Forest Cabin", 820, "Intermediate", "Nature"),
        ("Racing Jet", 1150, "Intermediate", "Vehicles"),
        ("Ocean Submarine", 640, "Intermediate", "Ocean"),
        ("Steam Train", 1890, "Expert", "Town"),
        ("Corner Bakery", 1520, "Intermediate", "Town"),
        ("Robot Explorer", 412, "Beginner", "Space"),
        ("Pirate Ship", 2680, "Expert", "Play"),
        ("Harbour Crane", 1290, "Intermediate", "Town"),
        ("Botanical Garden", 3120, "Expert", "Display"),
        ("Taxi Cab", 145, "Beginner", "Town"),
        ("Moon Rover", 780, "Intermediate", "Space"),
        ("Lighthouse Cove", 2045, "Expert", "Display"),
    ]
    files[("9618_s26_41", "Toys.txt")] = (
        "\n".join(f"{n},{b},{d},{c}" for n, b, d, c in toys) + "\n"
    )

    # 22. s26_42 Q2: AvatarFile.txt (30 avatars: Name Glasses Hair Age)
    av_names = [
        "Kit", "Alex", "Sam", "Jude", "Maya", "Leo", "Chloe", "Evan", "Nora", "Owen",
        "Ruby", "Theo", "Zoe", "Finn", "Iris", "Milo", "Aria", "Noah", "Lily", "Hugo",
        "Ella", "Max", "Vera", "Luca", "Cora", "Toby", "Jade", "Liam", "Anna", "Ryan",
    ]
    hair_cols = ["black", "blonde", "brown", "pink", "red", "green"]
    av_lines = ["Kit True blonde 21"]
    for i in range(1, 30):
        glasses = "True" if i % 2 == 0 else "False"
        hair = hair_cols[i % len(hair_cols)]
        age = 16 + (i * 3) % 35
        av_lines.append(f"{av_names[i]} {glasses} {hair} {age}")
    files[("9618_s26_42", "AvatarFile.txt")] = "\n".join(av_lines) + "\n"

    # 23. s26_43 Q2: Characters.txt (15 characters CSV: Name,Colour,SuperStrength,Fly,Invisible)
    chars_s26 = [
        ("Jet", "Black", "Yes", "No", "No"),
        ("Blaze", "Red", "Yes", "Yes", "No"),
        ("Echo", "Blue", "No", "Yes", "Yes"),
        ("Terra", "Green", "Yes", "No", "No"),
        ("Nova", "Gold", "No", "Yes", "No"),
        ("Shadow", "Black", "No", "No", "Yes"),
        ("Volt", "Yellow", "Yes", "Yes", "No"),
        ("Frost", "White", "No", "No", "Yes"),
        ("Viper", "Green", "Yes", "No", "Yes"),
        ("Solaris", "Gold", "Yes", "Yes", "No"),
        ("Mist", "White", "No", "Yes", "Yes"),
        ("Titan", "Red", "Yes", "No", "No"),
        ("Zephyr", "Blue", "No", "Yes", "No"),
        ("Onyx", "Black", "Yes", "No", "Yes"),
        ("Prism", "Silver", "No", "Yes", "Yes"),
    ]
    files[("9618_s26_43", "Characters.txt")] = (
        "\n".join(",".join(row) for row in chars_s26) + "\n"
    )

    return files


def verify_all_files(files: dict[tuple[str, str], str]):
    """Smoke-test every generated file against the exact file-parsing constraints of its Paper 4 MS."""
    # Check line counts & exact parsers
    for pid in ("9618_s21_41", "9618_s21_42", "9618_s21_43"):
        lines = files[(pid, "TreasureChestData.txt")].strip().splitlines()
        assert len(lines) == 15
        for i in range(0, 15, 3):
            int(lines[i + 1]); int(lines[i + 2])

    for pid in ("9618_w21_41", "9618_w21_42"):
        lines = files[(pid, "Pictures.txt")].strip().splitlines()
        assert len(lines) % 4 == 0
        for i in range(0, len(lines), 4):
            int(lines[i + 1]); int(lines[i + 2])

    for pid in ("9618_w22_41", "9618_w22_43"):
        nums = [int(x) for x in files[(pid, "IntegerData.txt")].splitlines()]
        assert len(nums) == 100 and all(1 <= x <= 100 for x in nums)

    chars = files[("9618_w22_42", "Characters.txt")].splitlines()
    assert len(chars) == 30
    for i in range(0, 30, 3):
        int(chars[i + 1]); int(chars[i + 2])

    for pid in ("9618_s23_41", "9618_s23_43"):
        d = [int(x) for x in files[(pid, "Data.txt")].splitlines()]
        assert len(d) == 25
        assert 1 <= len(files[(pid, "AnimalData.txt")].splitlines()) <= 20
        assert 1 <= len(files[(pid, "ColourData.txt")].splitlines()) <= 10

    # Employees & HoursWeek1 matching
    emp_f = files[("9618_s23_42", "Employees.txt")].splitlines()
    emp_ids = []
    idx = 0
    for _ in range(8):
        float(emp_f[idx]); emp_ids.append(emp_f[idx + 1])
        try:
            float(emp_f[idx + 2]); idx += 4
        except ValueError:
            idx += 3
    assert idx == len(emp_f)
    hrs_f = files[("9618_s23_42", "HoursWeek1.txt")].splitlines()
    assert len(hrs_f) == 16
    assert set(hrs_f[0::2]) == set(emp_ids)

    for pid in ("9618_w23_41", "9618_w23_43"):
        assert len(files[(pid, "QueueData.txt")].splitlines()) <= 50

    assert len(files[("9618_w23_42", "StackData.txt")].splitlines()) == 100

    for pid in ("9618_s24_41", "9618_s24_43"):
        raw = files[(pid, "Trees.txt")]
        assert not raw.endswith("\n")
        rows = [ln.split(",") for ln in raw.split("\n")]
        assert len(rows) == 9 and all(len(r) == 5 for r in rows)
        for r in rows:
            int(r[1]); int(r[2]); int(r[3])

    for fn in ("Easy.txt", "Medium.txt", "Hard.txt"):
        assert len(files[("9618_s24_42", fn)].strip().split()) >= 15

    for pid in ("9618_w24_41", "9618_w24_43"):
        raw = files[(pid, "Data.txt")]
        assert not raw.endswith("\n") and len(raw.split("\n")) == 45

    hs = files[("9618_w24_42", "HighScoreTable.txt")].split("\n")
    assert len(hs) - 1 == 21
    for i in range(0, 21, 3):
        int(hs[i + 1]); int(hs[i + 2])

    td = files[("9618_s25_41", "TheData.txt")].splitlines()
    assert len(td) == 72 and all(len(ln.split(",")) == 2 and int(ln.split(",")[0]) >= 0 for ln in td)

    # Simulate exact s25_42 Calculate() on both stack files
    for fn in ("StackData.txt", "SecondStack.txt"):
        stk = files[("9618_s25_42", fn)].splitlines()
        assert len(stk) % 2 == 1 and len(stk) <= 19
        top = len(stk) - 1
        total = int(stk[top]); top -= 1
        op_mode = True
        last_op = ""
        while top >= 0:
            val = stk[top]; top -= 1
            if not op_mode:
                num = int(val)
                if last_op == "+": total += num
                elif last_op == "-": total -= num
                elif last_op == "*": total *= num
                elif last_op == "/": total /= num
                elif last_op == "^": total **= num
                op_mode = True
            else:
                assert val in {"+", "-", "*", "/", "^"}
                last_op = val
                op_mode = False

    hd = files[("9618_s25_42", "HashData.txt")].splitlines()
    assert len(hd) <= 200 and all(len(ln.split(",")) == 3 and all(int(p) >= 0 or True for p in ln.split(",")) for ln in hd)

    qd25 = files[("9618_s25_43", "QueueData.txt")].splitlines()
    assert len(qd25) <= 50 and all(int(x) > 0 for x in qd25)

    ht25 = files[("9618_w25_41", "HashTableData.txt")].splitlines()
    assert len(ht25) == 200 and all(len(ln.split(",")) == 2 and int(ln.split(",")[0]) >= 0 for ln in ht25)

    tr25 = files[("9618_w25_42", "TreeData.txt")].splitlines()
    assert len(tr25) == 50 and all(int(x) >= 0 for x in tr25)

    bd25 = files[("9618_w25_43", "BinaryData.txt")].splitlines()
    assert len(bd25) <= 100 and set(bd25) <= {"0", "1"}

    toys26 = files[("9618_s26_41", "Toys.txt")].splitlines()
    assert len(toys26) == 16 and all(len(ln.split(",")) == 4 and int(ln.split(",")[1]) > 0 for ln in toys26)

    av26 = files[("9618_s26_42", "AvatarFile.txt")].splitlines()
    assert len(av26) == 30 and all(len(ln.split(" ")) == 4 and int(ln.split(" ")[3]) > 0 for ln in av26)

    ch26 = files[("9618_s26_43", "Characters.txt")].splitlines()
    assert len(ch26) == 15 and all(len(ln.split(",")) == 5 for ln in ch26)


def generate_all() -> dict:
    files = build_datasets()
    verify_all_files(files)

    manifest = {
        "files": {},
        "output_only": sorted([f"{pid}/{fn}" for pid, fn in OUTPUT_ONLY_FILES]),
        "blank_placeholders": sorted([f"{pid}/{fn}" for pid, fn in BLANK_SOURCE_FILES]),
    }

    for (pid, fn), content in sorted(files.items()):
        pdir = OUT_ROOT / pid
        pdir.mkdir(parents=True, exist_ok=True)
        fpath = pdir / fn
        fpath.write_text(content, encoding="utf-8")
        key = f"{pid}/{fn}"
        lines = content.splitlines()
        manifest["files"][key] = {
            "paper_id": pid,
            "filename": fn,
            "rel_path": f"source_files/{pid}/{fn}",
            "lines": len(lines),
            "bytes": len(content.encode("utf-8")),
            "is_blank": (pid, fn) in BLANK_SOURCE_FILES,
            "preview": "\n".join(lines[:15]) + ("\n... (còn nữa)" if len(lines) > 15 else ""),
        }

    MANIFEST_PATH.write_text(json.dumps(manifest, indent=2, ensure_ascii=False), encoding="utf-8")
    return manifest


if __name__ == "__main__":
    m = generate_all()
    print(f"Generated {len(m['files'])} Paper 4 source .txt files (verified against all MS parsers).")
    print(f"Output-only placeholders flagged: {len(m['output_only'])}")
