import json
import re
import sys


def clean_line(line: str) -> str:
    """마크다운 불릿과 doc-source 태그를 제거한다."""
    # doc-source-group 태그 제거
    line = re.sub(r"<doc-source-group>.*?</doc-source-group>", "", line)
    # 앞쪽 "- " 불릿 제거
    line = re.sub(r"^\s*-\s+", "", line)
    return line.strip()


def convert_section(section: dict, start_time=None) -> dict:
    """source 형식의 section을 format 형식으로 변환한다."""
    raw_lines = []
    for item in section.get("content", []):
        if not item.strip():
            continue
        raw_lines.extend(item.strip().split("\n"))

    cleaned = [clean_line(l) for l in raw_lines if clean_line(l)]

    return {
        "type": section.get("type"),
        "title": section.get("title"),
        "content": cleaned,
        "startTime": start_time if start_time is not None else section.get("startTime"),
    }


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else "source.json"
    dst = sys.argv[2] if len(sys.argv) > 2 else "output.json"

    with open(src, encoding="utf-8") as f:
        data = json.load(f)

    result = [convert_section(s) for s in data]

    with open(dst, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(f"{src} -> {dst} 변환 완료")


if __name__ == "__main__":
    main()
