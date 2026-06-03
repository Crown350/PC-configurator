from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app.models import db, SavedBuild, Order, Notification

account_bp = Blueprint('account', __name__, url_prefix='/account')


def _password_has_spaces(password: str) -> bool:
    return any(ch.isspace() for ch in password)


@account_bp.route('/')
@login_required
def profile():
    builds = SavedBuild.query.filter_by(user_id=current_user.id).order_by(SavedBuild.created_at.desc()).all()
    orders = Order.query.filter_by(user_id=current_user.id).order_by(Order.created_at.desc()).all()
    notifications = Notification.query.filter_by(user_id=current_user.id).order_by(Notification.created_at.desc()).all()

    for n in notifications:
        n.is_read = True
    db.session.commit()

    return render_template('account.html', builds=builds, orders=orders, notifications=notifications)


@account_bp.route('/change-password', methods=['POST'])
@login_required
def change_password():
    current_password = request.form.get('current_password', '')
    new_password = request.form.get('new_password', '')
    confirm_password = request.form.get('confirm_password', '')

    if not current_user.check_password(current_password):
        flash('Текущий пароль введён неверно.', 'danger')
        return redirect(url_for('account.profile'))

    if _password_has_spaces(new_password):
        flash('Новый пароль не должен содержать пробелы.', 'danger')
        return redirect(url_for('account.profile'))

    if len(new_password) < 6:
        flash('Новый пароль должен содержать не менее 6 символов.', 'danger')
        return redirect(url_for('account.profile'))

    if new_password != confirm_password:
        flash('Подтверждение пароля не совпадает.', 'danger')
        return redirect(url_for('account.profile'))

    current_user.set_password(new_password)
    db.session.commit()
    flash('Пароль успешно изменён.', 'success')
    return redirect(url_for('account.profile'))


@account_bp.route('/delete/<int:build_id>')
@login_required
def delete_build(build_id):
    build = SavedBuild.query.filter_by(id=build_id, user_id=current_user.id).first_or_404()
    db.session.delete(build)
    db.session.commit()
    flash('Сборка удалена.', 'info')
    return redirect(url_for('account.profile'))
