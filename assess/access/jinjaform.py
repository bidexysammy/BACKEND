from flask_wtf import FlaskForm
from wtforms.fields import StringField, PasswordField, DateField, SubmitField, RadioField
from wtforms.validators import DataRequired, Length, ValidationError, EqualTo

class simpleForm(FlaskForm):
    firstname = StringField('firstname', validators=[DataRequired()])
    lastname = StringField('lastname', validators=[DataRequired()])
    username = StringField('username', validators=[DataRequired()])
    password = PasswordField('password', validators=[DataRequired()])
    confirmpassword = PasswordField('confirmpassword', validators=[DataRequired(), EqualTo('password')])
    consumer = RadioField('Choose the one that applies to you', 
                          choices=[
                              ('Student', 'Student'), ('Facilitator', 'Facilitator')
                          ])
    submit = SubmitField('sign up')

class loginForm(FlaskForm):
    username = StringField()
    password = StringField()
    submit = SubmitField('Sign in')
    
    