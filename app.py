# jinja2は便利なので、bottleにjinja2を呼び出す仕組みは準備されています
from bottle import Bottle, run, jinja2_template as template

app = Bottle()

@app.route('/')
def index():
    # 第1引数はテンプレートファイル名、それ以降はテンプレートに引き渡す変数と値の組み合わせ
    return template('index.html', message="こんにちは、Bottle！")

if __name__ == '__main__':
    run(app, host='localhost', port=8086, debug=True)