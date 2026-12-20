from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from flask_login import login_user, logout_user, login_required
from app.models import db, User
from app.services import cart_service


auth_bp = Blueprint('auth', __name__, url_prefix='/auth')


def _password_has_spaces(password: str) -> bool:
    return any(ch.isspace() for ch in password)


def _login_preserving_cart(user: User) -> None:
    guest_cart = list(session.get(cart_service.BASE_CART_KEY, []))
    session.clear()
    login_user(user)
    if guest_cart:
        session[cart_service.BASE_CART_KEY] = guest_cart
        cart_service.merge_guest_cart_to_user()


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        email = request.form.get('email', '').strip()
        password = request.form.get('password', '')

        if not username or not email:
            flash('Заполните логин и email.', 'danger')
            return redirect(url_for('auth.register'))

        if _password_has_spaces(password):
            flash('Пароль не должен содержать пробелы.', 'danger')
            return redirect(url_for('auth.register'))

        if len(password) < 6:
            flash('Пароль должен содержать не менее 6 символов.', 'danger')
            return redirect(url_for('auth.register'))

        if User.query.filter((User.username == username) | (User.email == email)).first():
            flash('Пользователь с таким логином или email уже существует.', 'danger')
            return redirect(url_for('auth.register'))

        user = User(username=username, email=email)
        user.set_password(password)
        db.session.add(user)
        db.session.commit()

        _login_preserving_cart(user)
        flash('Регистрация выполнена. Вы вошли в систему.', 'success')
        return redirect(url_for('main.index'))

    return render_template('register.html')


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        user = User.query.filter_by(username=username).first()

        if user and user.check_password(password):
            _login_preserving_cart(user)
            flash('Вы успешно вошли в систему.', 'success')
            return redirect(url_for('main.index'))

        flash('Неверный логин или пароль.', 'danger')
    return render_template('login.html')


@auth_bp.route('/logout')
@login_required
def logout():
    logout_user()
    session.clear()
    flash('Вы вышли из аккаунта.', 'info')
    return redirect(url_for('main.index'))
