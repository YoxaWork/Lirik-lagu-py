import time

lirik = [
    ("Foto kita blur", 2.37, 1.5),
    ("Tak banyak yang kulihat", 2.5, 0.7),
    ("Foto kita blur", 2.37, 1.2),
    ("Tapi banyak yang aku ingat", 3.8, 0.3),
    ("Foto kita blur", 1.0, 1.5),
    ("Kita pernah begitu dekat", 2.2, 1.2),
    ("Foto kita blur", 2.2, 1.0),
    ("Kini memorinya kudekap", 4.10, 0.5),
]

for baris, durasi, jeda_akhir in lirik:
    kata = baris.split()

    tampil = ""
    for k in kata:
        tampil += k + " "
        print("\r" + tampil, end="", flush=True)
        time.sleep(durasi / len(kata))

    print()
    time.sleep(jeda_akhir)