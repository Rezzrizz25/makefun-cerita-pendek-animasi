#!/usr/bin/env python3
"""Layang-Layang Terakhir -- cerita pendek untuk animasi AI.

Program ini menulis satu cerita pendek berbahasa Indonesia ke
/output/entry.txt (maksimal 1000 karakter, UTF-8).
"""

import os

STORY = """Layang-Layang Terakhir

Di desa nelayan kecil, Nara yang berumur delapan tahun menerbangkan layang-layang dari baju terakhir ayahnya — kain biru yang masih menyimpan bau laut. Layang-layang itu menari tinggi di antara awan, lalu badai datang dan merobeknya di menara tua. Nara menangis semalaman, memeluk benang yang putus di tangannya.

Menjelang subuh, perahu-perahu nelayan tersesat dalam gelap badai. Lalu cahaya matahari pertama menyentuh kain sobek di menara itu — seberkas cahaya keemasan jatuh ke laut, seperti bintang yang menunjukkan jalan pulang. Satu per satu, perahu-perahu itu mengikuti cahaya itu sampai ke pantai, dan lonceng desa berdentang menyambut mereka.

"Ayah pulang," bisik Nara, sambil memeluk layang-layang sobeknya.

Sejak malam itu, setiap anak desa menerbangkan layang-layang dari kain kenangan mereka, dan langit desa itu tak pernah lagi gelap."""

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
