"""Small, local text-encoding recovery service."""

from __future__ import annotations

import io
from pathlib import Path

import chardet
from flask import Flask, render_template, request, send_file
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 2 * 1024 * 1024

COMMON_ENCODINGS = ("utf-8", "big5", "gb18030", "shift_jis", "utf-16")
SUPPORTED_DETECTIONS = {
    "utf-8",
    "utf-8-sig",
    "big5",
    "big5hkscs",
    "gb18030",
    "gb2312",
    "gbk",
    "shift_jis",
    "shift-jis",
    "utf-16",
}


def decode_text(content: bytes) -> tuple[str | None, str | None]:
    """Decode text bytes without claiming the detected encoding is certain."""
    candidates: list[str] = ["utf-8"]
    detected = chardet.detect(content).get("encoding")
    if detected and detected.lower() in SUPPORTED_DETECTIONS:
        candidates.append(detected)
    candidates.extend(COMMON_ENCODINGS[1:])

    for encoding in dict.fromkeys(candidates):
        try:
            return content.decode(encoding), encoding
        except (LookupError, UnicodeDecodeError):
            continue
    return None, None


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "GET":
        return render_template("index.html")

    uploaded = request.files.get("file")
    if uploaded is None or not uploaded.filename:
        return render_template("index.html", error="請選擇文字檔。"), 400

    filename = secure_filename(Path(uploaded.filename).name) or "restored.txt"
    text, encoding = decode_text(uploaded.read())
    if text is None:
        return render_template("index.html", error="無法以支援的編碼解讀此檔案。"), 422

    output = io.BytesIO(text.encode("utf-8"))
    response = send_file(
        output,
        as_attachment=True,
        download_name=f"utf8_{filename}",
        mimetype="text/plain; charset=utf-8",
    )
    response.headers["X-Detected-Encoding"] = encoding or "unknown"
    return response


if __name__ == "__main__":
    app.run(debug=False, port=5000)
