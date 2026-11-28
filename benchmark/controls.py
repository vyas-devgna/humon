#!/usr/bin/env python3
"""Build human reference controls locally. Publish hashes and metadata only."""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import struct
import zipfile
import zlib
import requests

from bs4 import BeautifulSoup

SOURCES = {
    "darwin": "https://darwin-online.org.uk/converted/published/1859_Origin_F373/1859_Origin_F373.html",
    "mobility": "https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0245886",
    "pss": "https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0246419",
    "social": "https://aclanthology.org/2020.emnlp-main.48/",
    "econ": "https://aclanthology.org/2021.econlp-1.1/",
    "bera": "https://docs.lib.purdue.edu/jpur/vol11/iss1/3",
    "otherug": "https://docs.lib.purdue.edu/jpur/vol11/iss1/4",
}
BAWE = "https://llds.ling-phil.ox.ac.uk/llds/xmlui/handle/20.500.14106/2539"
LIANG = "https://github.com/Weixin-Liang/ChatGPT-Detector-Bias"
CSV_ROOT = "download/csv_categorized/SS/level_4/"
CSV_FILES = ("0293c.csv", "0319a.csv", "0417c.csv")
L2_SUBPATH = "Data_and_Results/Human_Data/TOEFL_real_91/data.json"

def normalize(text):
    return " ".join(text.split())

def parsed(s):
    tokens = [r["word"] for r in csv.DictReader(io.StringIO(s))]
    text = " ".join(tokens[:160])
    text = re.sub(r"\s+([,.;:?!%)])", r"\1", text)
    text = re.sub(r"\(\s+", "(", text)
    return text

def read_bawe_entries(path, requested):
    if zipfile.is_zipfile(path):
        with zipfile.ZipFile(path) as archive:
            return {name: archive.read(name).decode("utf-8") for name in requested}
    # The archive server returned a partial stream. Read only complete, verified early members.
    buffer = path.read_bytes()
    pos = 0
    found = {}
    while len(found) < len(requested):
        magic, _, flag, method, _, _, crc, size, length, name_size, extra = struct.unpack_from(
            "<IHHHHHIIIHH", buffer, pos)
        if magic != 0x04034b50:
            raise ValueError("Unexpected ZIP local header")
        name = buffer[pos + 30:pos + 30 + name_size].decode()
        start = pos + 30 + name_size + extra
        if flag & 8:
            if method != 8:
                raise ValueError("Expected deflated ZIP stream member")
            inflater = zlib.decompressobj(-15)
            member = inflater.decompress(buffer[start:])
            if not inflater.eof:
                raise ValueError("ZIP member is incomplete")
            finish = len(buffer) - len(inflater.unused_data)
            desc = finish + (4 if buffer[finish:finish+4] == b"PK\x07\x08" else 0)
            crc, size, length = struct.unpack_from("<III", buffer, desc)
            if size != finish - start:
                raise ValueError("Wrong compressed size")
            pos = desc + 12
        else:
            member = buffer[start:start + size]
            if method == 8:
                member = zlib.decompress(member, -15)
            elif method != 0:
                raise ValueError("Unsupported ZIP compression")
            pos = start + size
        if name in requested:
            if len(member) != length or zlib.crc32(member) != crc:
                raise ValueError("Damaged ZIP member")
            found[name] = member.decode("utf-8")
    return found

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--cache", required=True, type=Path)
    p.add_argument("--bawe", required=True, type=Path)
    p.add_argument("--liang", required=True, type=Path)
    p.add_argument("--local-text", required=True, type=Path)
    p.add_argument("--manifest", required=True, type=Path)
    args = p.parse_args()
    rows = []
    def add(id_, origin, field, section, year, url, title, text, extractor, rights):
        text = normalize(text)
        if len(text.split()) < 45:
            raise ValueError(f"Unexpected short text: {id_}")
        rows.append({"id": id_, "split": "human-controls", "variant": "human",
             "model_alias": "human", "repeat": "1", "origin": origin, "field": field,
             "section": section, "year": year, "source": url, "title": title,
             "rights": rights, "extraction": extractor,
             "sha256": hashlib.sha256(text.encode()).hexdigest(), "text": text})
    args.cache.mkdir(parents=True, exist_ok=True)
    for key, url in SOURCES.items():
        cached = args.cache / (key + ".html")
        if not cached.exists():
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            cached.write_bytes(response.content)
        page = BeautifulSoup(cached.read_bytes(), "html.parser")
        title_node = page.select_one('meta[name=citation_title]')
        title = title_node["content"] if title_node else page.title.get_text(strip=True)
        if key == "darwin":
            text = next(e.get_text() for e in page.find_all("p") if "WHEN on board" in e.get_text())
            add("C01", "historical", "natural history", "introduction", 1859, url,
                "On the Origin of Species, Charles Darwin", text, "Opening paragraph of introduction", "public domain original")
            continue
        if key in ("mobility", "pss"):
            text = " ".join(x.get_text(" ", strip=True) for x in page.select("div.abstract p"))
            field = "transport" if key == "mobility" else "health economics"
        elif key in ("social", "econ"):
            locate = next(h for h in page.find_all(["h3","h4","h5"]) if h.get_text(strip=True) == "Abstract")
            text = locate.find_next("div").get_text(" ", strip=True)
            field = "computer science"
        else:
            locate = next(h for h in page.find_all(["h2","h3"]) if "Abstract" in h.get_text(strip=True))
            text = locate.find_next("p").get_text(" ", strip=True)
            field = "sociology" if key == "bera" else "developmental psychology"
        origin = "undergraduate journal" if key in ("bera","otherug") else "pre-ChatGPT contemporary publication"
        rights = "CC BY-NC-ND, journal statement; full abstract scored locally" if key in ("bera","otherug") else "CC BY"
        add(f"C{len(rows)+1:02}", origin, field, "abstract", 2020 if key == "social" else 2021,
            url, title, text, "Full HTML abstract, whitespace normalization", rights)
    members = read_bawe_entries(args.bawe, [CSV_ROOT + name for name in CSV_FILES])
    for name in CSV_FILES:
        entry = CSV_ROOT + name
        text = members[entry]
        add(f"C{len(rows)+1:02}", "postgraduate coursework", "social sciences", "opening", "2004–2007",
            BAWE, "BAWE, " + entry, parsed(text), "First 160 parsed tokens, common punctuation joined",
            "BAWE CC BY-NC-SA 3.0 per Oxford record; research use")
    repo_sha = subprocess.check_output(["git","-C",str(args.liang),"rev-parse","HEAD"], text=True).strip()
    data = json.loads((args.liang / L2_SUBPATH).read_text())
    for i, row in enumerate(data[:4]):
        text = row["document"]
        if not isinstance(text, str):
            raise TypeError("Unexpected TOEFL data schema")
        add(f"C{len(rows)+1:02}", "L2 labelled TOEFL", "English language assessment", "timed essay sample", "pre-ChatGPT",
            f"{LIANG}/blob/{repo_sha}/{L2_SUBPATH}", f"Liang et al. data, index {i}", text,
            "Full analysis text in authors’ research release, whitespace normalization",
            "Authors’ research release; raw text redistribution rights unverified, kept local")
    args.local_text.write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n")
    args.manifest.write_text(json.dumps([{k:v for k,v in r.items() if k != "text"} |
        {"words": len(r["text"].split())} for r in rows], indent=2, ensure_ascii=False) + "\n")
    print(len(rows), "human controls")
if __name__ == "__main__":
    main()
