"""Item 29: DeepL A/B on 207 sentences. A = today's request (sentence only), B = same + context.

Reads only files (sample CSV, sentence lists exported read-only from prod). Writes only files.
Calls only api-free.deepl.com; stops on 403/456 and never falls back to the paid host.
Usage: python3 -I deepl_ab.py <sample.csv> <sentences.csv> <titles.csv> <out_dir> [--run]
The key is read from the DEEPL_API_KEY environment variable and never written anywhere.
"""
import csv
import json
import os
import random
import re
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request

SEED = 20261225
HOST = "https://api-free.deepl.com"
PREVIOUS = 3
NEXT = 2
MIN_REMAINING = 100_000


def norm(text):
    text = unicodedata.normalize("NFC", re.sub(r"\s+", " ", text.strip()))
    return text.strip("\"“”'‘’ ")


def read_csv(path):
    with open(path, encoding="utf-8-sig") as f:
        lines = [l for l in f if not l.startswith("Output format")]
    return list(csv.DictReader(lines))


def locate(rows, sentences_path, titles_path):
    by_text = {}
    for r in read_csv(sentences_path):
        by_text.setdefault(int(r["ReadingTextId"]), []).append(r["OriginalText"])
    titles = {int(r["Id"]): r["Title"] for r in read_csv(titles_path)}
    located, missing = [], []
    for row in rows:
        text_id = int(row["metin_id"])
        sentences = by_text.get(text_id, [])
        target = norm(row["ingilizce"])
        index = next((i for i, s in enumerate(sentences) if norm(s) == target), None)
        if index is None:
            missing.append(row["no"])
            continue
        context = " ".join(
            [titles.get(text_id, "")]
            + sentences[max(0, index - PREVIOUS):index]
            + sentences[index + 1:index + 1 + NEXT]
        ).strip()
        located.append({**row, "context": context})
    return located, missing


def request(key, path, fields=None):
    data = urllib.parse.urlencode(fields).encode() if fields else None
    req = urllib.request.Request(HOST + path, data=data, headers={"Authorization": "DeepL-Auth-Key " + key})
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.load(resp)


def main():
    sample, sentences, titles, out_dir = sys.argv[1:5]
    run = "--run" in sys.argv
    rows = read_csv(sample)
    located, missing = locate(rows, sentences, titles)
    text_chars = sum(len(r["ingilizce"]) for r in located)
    print(f"rows {len(rows)}, located {len(located)}, missing {missing}")
    print(f"billed characters (A + B text): {2 * text_chars}; context characters: {sum(len(r['context']) for r in located)}")
    if not run:
        return
    if missing:
        sys.exit("stop: some sample sentences were not found in their text")

    key = os.environ.get("DEEPL_API_KEY", "")
    if not key.endswith(":fx"):
        sys.exit("stop: key is not a free plan key")
    usage = request(key, "/v2/usage")
    remaining = usage["character_limit"] - usage["character_count"]
    if remaining < MIN_REMAINING:
        sys.exit(f"stop: remaining quota {remaining} < {MIN_REMAINING}")
    print(f"usage before: {usage}")

    rng = random.Random(SEED)
    results, timings = [], []
    for row in located:
        base = {"text": row["ingilizce"], "source_lang": "EN", "target_lang": "TR"}
        out = {}
        for arm, fields in (("A", base), ("B", {**base, "context": row["context"]})):
            started = time.monotonic()
            try:
                out[arm] = request(key, "/v2/translate", fields)["translations"][0]["text"]
            except urllib.error.HTTPError as e:
                if e.code in (403, 456):
                    sys.exit(f"stop: DeepL returned {e.code} at row {row['no']}; not falling back to the paid host")
                raise
            timings.append(time.monotonic() - started)
        flip = rng.random() < 0.5
        results.append((row, out, flip))

    os.makedirs(out_dir, exist_ok=True)
    blind = os.path.join(out_dir, "2026-12-25_deepl_deneyi_kor.csv")
    answer = os.path.join(out_dir, "2026-12-25_deepl_deneyi_anahtar.csv")
    with open(blind, "w", encoding="utf-8", newline="") as f, open(answer, "w", encoding="utf-8", newline="") as g:
        bw, aw = csv.writer(f), csv.writer(g)
        bw.writerow(["no", "metin_id", "ingilizce", "ceviri_1", "ceviri_2"])
        aw.writerow(["no", "grup", "ceviri_1", "ceviri_2"])
        for row, out, flip in results:
            first, second = ("B", "A") if flip else ("A", "B")
            bw.writerow([row["no"], row["metin_id"], row["ingilizce"], out[first], out[second]])
            aw.writerow([row["no"], row["grup"], first, second])
    usage_after = request(key, "/v2/usage")
    print(f"usage after: {usage_after}; spent {usage_after['character_count'] - usage['character_count']}")
    print(f"mean response {sum(timings) / len(timings):.3f}s over {len(timings)} requests")


if __name__ == "__main__":
    main()
