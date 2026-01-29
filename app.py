from flask import Flask, request, render_template, send_file, redirect, url_for
import chardet
import io
import os

app = Flask(__name__)

def try_restore(content):
    # 1. First try with chardet
    detection = chardet.detect(content)
    encoding = detection['encoding']
    
    try:
        if encoding:
            return content.decode(encoding), encoding
    except:
        pass

    # 2. If failed, brute force common encodings
    common_encodings = ['utf-8', 'gbk', 'big5', 'shift_jis', 'latin-1', 'utf-16']
    for enc in common_encodings:
        try:
            return content.decode(enc), enc
        except:
            continue
            
    return None, None

@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        if 'file' in request.files:
            file = request.files['file']
            if file and file.filename != '':
                content = file.read()
                text, detected_enc = try_restore(content)
                
                if text:
                    # Return as a downloadable fixed file
                    output = io.BytesIO(text.encode('utf-8'))
                    return send_file(
                        output,
                        as_attachment=True,
                        download_name=f"fixed_{file.filename}",
                        mimetype='text/plain'
                    )
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
