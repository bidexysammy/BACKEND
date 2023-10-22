from flask_wtf import FlaskForm
from wtforms.fields import StringField, PasswordField, DateField, SubmitField
from wtforms.validators import DataRequired, Length, ValidationError  
from flaskblog.models import User

class LoginForm(FlaskForm):
    username = StringField("", validators=[DataRequired(), Length(min=2, max=30)])
    password = PasswordField("", validators=[DataRequired()])
    submit = SubmitField("Log in")
    

class RegistrationForm(FlaskForm):
    username = StringField("", validators=[DataRequired(), Length(min=2, max=30)])
    lastname = StringField("", validators=[DataRequired(), Length(min=2, max=30)])
    dob = DateField("", validators=[DataRequired()])
    Phonenumber = StringField("", validators=[DataRequired()])
    email = StringField("", validators=[DataRequired()])
    password = PasswordField("", validators=[DataRequired()])
    ConfirmPassword = PasswordField("", validators=[DataRequired()])
    submit = SubmitField("Submit")
    
    def validate_username(self, username):
        user = User.query.filter_by(username=username.data).first()
        if user:
            raise ValidationError('That username is taken already. Please choose a different one')
        
    def validate_email(self, email):
        user = User.query.filter_by(email=email.data).first()
        if user:
            raise ValidationError('That email is taken already. Please choose a different one.')