#!/usr/bin/env python3
"""Cerita Pendek Terbaik untuk Animasi AI.

Writes one original Indonesian short story to /output/entry.txt.
Pure standard library, deterministic output, no network, no randomness,
no time access. The story is a fixed string.
"""

import os

STORY = (
    "Di Pasar Senen, Laras menjual suara dalam botol kaca. Hujan di atap seng, "
    "tawa anak-anak, azan subuh \u2014 semua ia tangkap sebelum pasar bangun, "
    "lalu ia tutup rapat-rapat.\n"
    "\n"
    "Suatu malam, seorang bocah datang membawa uang receh yang dihitungnya "
    "tiga kali. \"Untuk Nenek,\" katanya. \"Nenek buta, dan rindu suara pasar "
    "kampung kami.\"\n"
    "\n"
    "Laras menggeleng. Botol \"Pasar Pagi\" tinggal satu, harganya tiga kali "
    "lipat uang bocah itu. Bocah itu menunduk, lalu berbalik pergi.\n"
    "\n"
    "\"Tunggu,\" kata Laras. Ia membuka botol itu sedikit, lalu meniupkan "
    "suara dari mulutnya sendiri: ayam berkokok, gerobak berderit, penjual "
    "sayur berteriak. Ia menutup botol itu dan menyerahkannya.\n"
    "\n"
    "Bocah itu berlari pulang. Di rumah, Nenek membuka botol itu, dan pasar "
    "pagi mengalir keluar. Nenek tersenyum, menyebut satu demi "
    "satu nama penjual yang sudah lama ia lupakan. \"Dengar,\" bisiknya, "
    "\"kampung kita pulang.\"\n"
)


def main():
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
