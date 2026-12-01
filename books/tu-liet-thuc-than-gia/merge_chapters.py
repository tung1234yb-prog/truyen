import json
import glob
import os

BOOK_DIR = os.path.dirname(os.path.abspath(__file__))
TRANS_DIR = os.path.join(BOOK_DIR, "translated")
CHAPTERS_JSON = os.path.join(BOOK_DIR, "chapters.json")
BOOKS_JSON = os.path.abspath(os.path.join(BOOK_DIR, "..", "..", "books.json"))

def main():
    os.makedirs(TRANS_DIR, exist_ok=True)
    existing = {}
    if os.path.exists(CHAPTERS_JSON):
        with open(CHAPTERS_JSON, "r", encoding="utf-8") as f:
            for ch in json.load(f):
                existing[ch["chapterNumber"]] = ch

    for path in sorted(glob.glob(os.path.join(TRANS_DIR, "ch*.json"))):
        try:
            with open(path, "r", encoding="utf-8") as f:
                ch = json.load(f)
            num = int(ch["chapterNumber"])
            existing[num] = {
                "id": ch.get("id", f"chuong-{num}"),
                "chapterNumber": num,
                "title": ch["title"].strip(),
                "content": ch["content"].strip()
            }
        except Exception as e:
            print(f"Error reading {path}: {e}")

    merged = [existing[k] for k in sorted(existing.keys())]
    with open(CHAPTERS_JSON, "w", encoding="utf-8") as f:
        json.dump(merged, f, ensure_ascii=False, indent=2)

    if os.path.exists(BOOKS_JSON) and merged:
        with open(BOOKS_JSON, "r", encoding="utf-8") as f:
            books = json.load(f)
        for b in books:
            if b.get("id") == "tu-liet-thuc-than-gia":
                b["chapterCount"] = len(merged)
                b["latestChapter"] = merged[-1]["title"]
        with open(BOOKS_JSON, "w", encoding="utf-8") as f:
            json.dump(books, f, ensure_ascii=False, indent=2)
    print(f"Merged {len(merged)} chapters.")

if __name__ == "__main__":
    main()
