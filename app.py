from flask import Flask, request

app = Flask(__name__)

# -------------------------
#  Home Page
# -------------------------
@app.route('/')
def home():
    return '''
        <h1>Welcome to Flask Practice App</h1>
        <ul>
            <li><a href="/login">Login Form</a></li>
            <li><a href="/feedback">Feedback Form</a></li>
            <li><a href="/submit">Submit (GET & POST Example)</a></li>
        </ul>
    '''


# -------------------------
# 🔐 LOGIN FORM
# -------------------------
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        if username and password:
            return f"<h2>Welcome, {username}!</h2><a href='/login'>Go Back</a>"
        else:
            return "<h3 style='color:red;'>Error: Both fields are required!</h3><a href='/login'>Try Again</a>"

    return '''
        <h2>Login Form</h2>
        <form method="POST">
            Username: <input type="text" name="username"><br><br>
            Password: <input type="password" name="password"><br><br>
            <input type="submit" value="Login">
        </form>
        <br><a href="/"> Home</a>
    '''


# -------------------------
#  FEEDBACK FORM
# -------------------------
@app.route('/feedback', methods=['GET', 'POST'])
def feedback():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')

        return f"""
            <h2>Feedback Received</h2>
            <p><b>Name:</b> {name}</p>
            <p><b>Email:</b> {email}</p>
            <p><b>Message:</b> {message}</p>
            <br><a href='/feedback'>Submit Again</a> | <a href='/'>Home</a>
        """

    return '''
        <h2>Feedback Form</h2>
        <form method="POST">
            Name: <input type="text" name="name"><br><br>
            Email: <input type="email" name="email"><br><br>
            Message:<br>
            <textarea name="message" rows="4" cols="40"></textarea><br><br>
            <input type="submit" value="Submit Feedback">
        </form>
        <br><a href="/"> Home</a>
    '''


# -------------------------
#  SUBMIT ROUTE (GET + POST)
# -------------------------
@app.route('/submit', methods=['GET', 'POST'])
def submit():
    if request.method == 'GET':
        return '''
            <h3>This is a GET request — showing the form!</h3>
            <form method="POST">
                Enter something: <input type="text" name="data">
                <input type="submit" value="Send via POST">
            </form>
            <br><a href="/"> Home</a>
        '''
    elif request.method == 'POST':
        data = request.form.get('data')
        return f"<h3>This is a POST request — you entered: {data}</h3><a href='/submit'>Go Back</a>"


# -------------------------
# Run Flask App
# -------------------------
if __name__ == '__main__':
    app.run(debug=True)