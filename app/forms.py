
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, PasswordField, \
    BooleanField, TextAreaField, SelectField
from wtforms.validators import DataRequired, Length, Email,\
    EqualTo

class EditProfileForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    about_me = TextAreaField('About me', validators=[Length(min=0, max=140)])
    submit = SubmitField('Edit Profile')



class AddProductForm(FlaskForm):
    """Product Form"""
    product_name = StringField('Product Name', validators=[DataRequired(), Length(1, 63)])
    product_description = TextAreaField('Product Description', validators=[DataRequired()])
    stock_available = SelectField('Stock Available', choices=[
        (1, 1), (2, 2), (3, 3), (4, 4), (5, 5)
    ])
    submit = SubmitField('Add Product')
    
 

class RegisterForm(FlaskForm):
    """Register Form"""
    username = StringField('username', validators=[DataRequired(), Length(1, 63)])
    email = StringField('email', validators=[DataRequired(), Email()])
    password = PasswordField('password', validators=[DataRequired()])
    confirm_password = PasswordField('confirm password', validators=[DataRequired(), EqualTo("password")])
    submit = SubmitField('Register')



class LoginForm(FlaskForm):
    """Login Form"""
    username = StringField('username', validators=[DataRequired(), Length(1, 63)])
    password = PasswordField('password', validators=[DataRequired()])
    remember_me = BooleanField('Keep me logged in')
    submit = SubmitField('Login')



class PostForm(FlaskForm):
    """Comment form"""
    body = TextAreaField('Body', validators=[DataRequired()])
    submit = SubmitField('Post')