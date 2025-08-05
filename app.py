from bottle import Bottle, run

app = Bottle()

#  http://localost:8086/ のアクセスに対応
@app.route('/')
def index():
    return '<h1>トップページ</h1>'

#  http://localost:8086/about のアクセスに対応
@app.route('/about')
def about():
    return '<h1>このサイトについて</h1>'

if __name__ == '__main__':
    run(app, host='localhost', port=8086, debug=True)