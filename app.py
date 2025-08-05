from bottle import Bottle, run, request, jinja2_template as template

app = Bottle()

# methodのGET, POSTを受信するルーティング。DELETEや他のmethodは受付けない
@app.route('/', method=['GET', 'POST'])
def index():
    name = ""
    error = ""
    # methodがPOSTの場合の分岐
    if request.method == 'POST':
        # フォームのname属性が"name"のフィールドの値を受け取る
        # 日本語で送られてくると文字化けする(対応は後章)
        name = request.forms.get('name', '').strip()
        # もし、name属性の値が空文字列ならエラーをせっと
        if not name:
            error = "名前を入力してください。"

    # nameとerrorの両方を渡す
    return template('form.html', name=name, error=error)

if __name__ == '__main__':
    run(app, host='localhost', port=8086, debug=True)