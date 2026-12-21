"""Entry untuk bounty Santa's Late Delivery Excuse."""

# Joke-nya: keterlambatan Santa disalahkan ke birokrasi rusa kutub —
# serikat rusa menuntut GPS, sementara Rudolph mogok jadi lampu depan.
# Dua keluhan modern bertabrakan dengan mitos Natal; punchline di akhir.
# Revisi: "headlight" dibiarkan menutup kalimat agar mogoknya Rudolph
# jadi gambar terakhir yang diingat juri.
ENTRY = (
    "Sorry I'm late — the reindeer union demanded GPS, "
    "and Rudolph refused to be the headlight."
)

MAX_CHARS = 120


def main() -> None:
    assert "\n" not in ENTRY, "Entry must be a single line."
    assert len(ENTRY) <= MAX_CHARS, f"Entry exceeds {MAX_CHARS} characters."
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
