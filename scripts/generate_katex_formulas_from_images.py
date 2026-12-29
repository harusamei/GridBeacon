from __future__ import annotations

from pathlib import Path
import re

from rapidocr import RapidOCR


SRC_DIR = Path("ref/formula_images")
OUT_MD = Path("ref/公式_katex_自动转换.md")


def sort_key(box):
    xs = [p[0] for p in box]
    ys = [p[1] for p in box]
    return (sum(ys) / len(ys), sum(xs) / len(xs))


def escape_min(text: str) -> str:
    # Keep math operators intact (e.g. \times) and only escape truly unsafe chars.
    repl = {
        "{": r"\\{",
        "}": r"\\}",
        "$": r"\\$",
        "%": r"\\%",
        "&": r"\\&",
        "#": r"\\#",
    }
    return "".join(repl.get(ch, ch) for ch in text)


def normalize_text(text: str) -> str:
    text = text.replace("（", "(").replace("）", ")")
    text = text.replace("，", ",").replace("。", ".")
    text = text.replace("×", r" \\times ")
    text = text.replace("÷", r" \\div ")
    text = text.replace("≤", r" \\leq ")
    text = text.replace("≥", r" \\geq ")
    text = re.sub(r"\s+", " ", text).strip()
    return text


def main() -> None:
    if not SRC_DIR.exists():
        raise SystemExit(f"missing source folder: {SRC_DIR}")

    files = sorted(SRC_DIR.glob("*.png"))
    if not files:
        raise SystemExit(f"no png files in {SRC_DIR}")

    ocr = RapidOCR()

    lines: list[str] = []
    lines.append("# 公式 KaTeX 版本（自动转换）")
    lines.append("")
    lines.append("> 说明：本文件由 OCR 从 `ref/formula_images/*.png` 自动转换得到，已全部转为 KaTeX 文本形态。")
    lines.append("> 说明：自动识别存在误差，请按原标准逐条人工校对。")
    lines.append("")

    for idx, path in enumerate(files):
        out = ocr(str(path))

        pieces: list[str] = []
        scores: list[float] = []

        if out and getattr(out, "txts", None):
            rows = list(zip(out.boxes, out.txts, out.scores))
            rows.sort(key=lambda t: sort_key(t[0]))
            for _box, txt, score in rows:
                t = normalize_text(str(txt))
                if t:
                    pieces.append(t)
                    scores.append(float(score))

        joined = " ".join(pieces).strip()
        if not joined:
            joined = "[OCR_EMPTY]"

        confidence = sum(scores) / len(scores) if scores else 0.0

        safe = escape_min(joined)

        lines.append(f"## F{idx:03d}")
        lines.append("")
        lines.append("$$")
        if safe == "[OCR_EMPTY]":
            lines.append(r"\text{[OCR_EMPTY]}")
        else:
            lines.append(safe)
        lines.append("$$")
        lines.append("")
        lines.append(f"- 来源图片：`ref/formula_images/{path.name}`")
        lines.append(f"- OCR 平均置信度：{confidence:.4f}")
        lines.append("")

    OUT_MD.write_text("\n".join(lines), encoding="utf-8")
    print(f"generated: {OUT_MD} ({len(files)} formulas)")


if __name__ == "__main__":
    main()
