from bottle import Bottle, run

app = Bottle()

@app.route('/')
def index():
    return "Hello Bottle!"

if __name__ == '__main__':
    run(app, host='localhost', port=8086, debug=True)