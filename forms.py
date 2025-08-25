from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, BooleanField, TextAreaField, IntegerField, DateTimeLocalField
from wtforms.validators import DataRequired, Email, Length, EqualTo, NumberRange

class SignupForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired(), Length(min=2, max=120)])
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Password", validators=[DataRequired(), Length(min=6)])
    confirm = PasswordField("Confirm Password", validators=[DataRequired(), EqualTo("password")])
    submit = SubmitField("Sign Up")

class LoginForm(FlaskForm):
    email = StringField("Email", validators=[DataRequired(), Email()])
    password = PasswordField("Password", validators=[DataRequired()])
    remember = BooleanField("Remember me")
    submit = SubmitField("Log In")

class EventForm(FlaskForm):
    title = StringField("Title", validators=[DataRequired(), Length(min=3, max=200)])
    description = TextAreaField("Description")
    date = DateTimeLocalField("Event Date & Time", format="%Y-%m-%dT%H:%M", validators=[DataRequired()])
    venue = StringField("Venue", validators=[DataRequired(), Length(min=2, max=200)])
    rules = TextAreaField("Rules/Notes")
    fees = IntegerField("Fees (₹)", default=0, validators=[NumberRange(min=0)])
    submit = SubmitField("Save Event")
