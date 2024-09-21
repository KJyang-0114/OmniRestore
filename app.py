from flask import Flask, request, render_template
from flask_babel import Babel, _

app = Flask(__name__)
babel = Babel(app)

# 设置语言选择器
@babel.localeselector
def get_locale():
    return request.accept_languages.best_match(['en', 'zh_TW', 'zh_CN'])

@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)

# 检测编码函数
def detect_encoding(content):
    result = chardet.detect(content)
    return result['encoding']

# 将文本恢复为指定编码
def recover_text(input_text, target_encoding='utf-8'):
    detected_encoding = detect_encoding(input_text.encode())
    
    if detected_encoding:
        decoded_content = input_text.encode().decode(detected_encoding)
    else:
        # 使用默认 UTF-8 解码
        decoded_content = input_text.encode().decode('utf-8', errors='replace')
    
    # 将文本重新编码为目标编码
    utf8_content = decoded_content.encode(target_encoding)
    
    return utf8_content.decode(target_encoding)

@app.route('/', methods=['GET', 'POST'])
def index():
    recovered_text = None
    original_encoding = None
    error = None
    
    if request.method == 'POST':
        if 'file' in request.files:
            file = request.files['file']
            if file and file.filename.endswith('.txt'):
                try:
                    content = file.read()
                    original_encoding = detect_encoding(content)
                    recovered_text = content.decode(original_encoding).encode('utf-8').decode('utf-8')

                    # 保存修复后的内容到内存中的临时文件
                    temp_file = io.BytesIO(recovered_text.encode('utf-8'))
                    temp_file.seek(0)

                    # 生成下载文件
                    return send_file(temp_file, as_attachment=True, 
                                     download_name='recovered_file.txt', mimetype='text/plain')
                except Exception as e:
                    error = f"修复过程中发生错误: {str(e)}"
            else:
                error = "请上传有效的文本文件 (.txt)。"
        else:
            input_text = request.form.get('inputStr', '')
            if input_text:
                try:
                    original_encoding = detect_encoding(input_text.encode())
                    recovered_text = recover_text(input_text)

                    # 保存修复后的内容到内存中的临时文件
                    temp_file = io.BytesIO(recovered_text.encode('utf-8'))
                    temp_file.seek(0)

                    # 生成下载文件
                    return send_file(temp_file, as_attachment=True, 
                                     download_name='recovered_text.txt', mimetype='text/plain')
                except Exception as e:
                    error = f"修复过程中发生错误: {str(e)}"
            else:
                error = "请输入有效的乱码文本或上传文件。"
    
    return render_template('index.html', recovered_text=recovered_text, 
                           original_encoding=original_encoding, error=error)

if __name__ == '__main__':
    app.run(debug=True)
@app.route('/download', methods=['POST'])
def download():
    recovered_text = request.form.get('recovered_text', '')
    temp_file = io.BytesIO(recovered_text.encode('utf-8'))
    temp_file.seek(0)
    return send_file(temp_file, as_attachment=True, 
                     download_name='recovered_text.txt', mimetype='text/plain')