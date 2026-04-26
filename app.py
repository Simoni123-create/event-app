from flask import Flask, request

app = Flask(__name__)

@app.route('/')
def home():
    return '''
    <h2>Event Registration</h2>
    <form method="post" action="/register">
        Name: <input type="text" name="name"><br>
        Email: <input type="text" name="email"><br>
        <input type="submit" value="Register">
    </form>
    '''

@app.route('/register', methods=['POST'])
def register():
    name = request.form['name']
    return f"{name} registered successfully!"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)