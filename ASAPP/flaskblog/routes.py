from  time import localtime, strftime
from flask import render_template, url_for, flash, redirect, request, session
from flaskblog.Myforms import RegistrationForm, LoginForm
from flaskblog import app, db, Bcrypt
from flaskblog.models import User, Blog
from flask_socketio import SocketIO, send, emit, join_room, leave_room
from flask_login import login_user, current_user, logout_user, login_required
bcrypt = Bcrypt(app)
socketio = SocketIO(app)

users = {}

@app.route("/register", methods=['GET', 'POST'])
def register():
    form = RegistrationForm(request.form)
    if form.validate_on_submit():
        username = request.form['username']
        lastname = request.form['lastname']
        email = request.form['email']
        password = request.form['password']
        session['username'] = request.form['username']
        session['email'] = request.form['email']
        hash_pw = bcrypt.generate_password_hash(password).decode('utf-8')
        newuser = User(username=username, lastname=lastname, email=email, password=hash_pw)
        db.session.add(newuser)
        db.session.commit()
        flash('Account created successfully! You can now login' 'success')
        return redirect(url_for('homepage'))
    return render_template('register.html', title='Register', form=form) 

@app.route("/home", methods=['GET', 'POST'])
def homepage():
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        image_file = url_for('static', filename='profile_pics/'+ current_user.image_file)   
        if user and bcrypt.check_password_hash(user.password, form.password.data):
            login_user(user, remember=True)
            return redirect(url_for('content'))
    else:
        flash('Login Unsuccessful. Please check username and password', 'danger')
    return render_template('index.html', form=form)
   
@app.route("/content", methods=['GET', 'POST'])
def content():
    return render_template('new.html')

@app.route("/logout")
def logout():
    logout_user()
    return redirect(url_for('home'))


@app.route("/friend")
def friend():
    friends = User.query.all()
    return render_template('newfriend.html', friends=friends)

@app.route("/chat", methods=['GET', 'POST'])
def chat():
    return render_template('mockup.html', username='saheed')

@app.route('/stored')
def stored():
    stored_var = User.query.all()
    return render_template("mockup.html", stored_var=stored_var)

@app.route("/profile")
def profile(): 
    return render_template('profile.html')
 
     
@app.route("/newchat")
def newchat():
    return render_template("message.html")
    
    
@socketio.on("connect")
def handle_connect():
    print("client connected")
    
@socketio.on("user_join")
def handle_user_join(username):
    print(f"User {username} joined!")
    users[username] = request.sid
    
@socketio.on("new_message")
def handle_new_message(message):
    print(f"New message: {message}")
    friends = User.query.all()
    username = None
    for user in friends:
        if friends[user] == request.sid:
            username = user
    emit("chat", {"message": message, "username": username}, broadcast=True)
    
if __name__=="__main__":
    socketio.run(app, debug=True)


            
            
            
    

    
