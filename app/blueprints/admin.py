
import math
from functools import wraps
from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user
from app.models import (
    db,
    Component,
    ReadyBuild,
    ReadyBuildItem,
    SavedBuildItem,
    BuildDraftItem,
    CartItem,
    Order,
    OrderItem,
    Notification,
)
from app.constants import CATEGORY_ORDER, ORDER_STATUSES

admin_bp = Blueprint('admin', __name__, url_prefix='/admin')


def admin_required(view_func):
    @wraps(view_func)
    def wrapper(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin:
            flash('Доступ разрешён только администратору.', 'danger')
            return redirect(url_for('main.index'))
        return view_func(*args, **kwargs)
    return wrapper


@admin_bp.route('/')
@login_required
@admin_required
def admin_index():
    components = Component.query.order_by(Component.category.asc(), Component.name.asc()).all()
    builds = ReadyBuild.query.order_by(ReadyBuild.budget.asc()).all()
    orders_count = Order.query.count()
    return render_template(
        'admin.html',
        components=components,
        builds=builds,
        categories=CATEGORY_ORDER,
        orders_count=orders_count,
    )


@admin_bp.route('/orders')
@login_required
@admin_required
def orders_list():
    orders = Order.query.order_by(Order.created_at.desc()).all()
    return render_template('admin_orders.html', orders=orders)


@admin_bp.route('/orders/<int:order_id>', methods=['GET', 'POST'])
@login_required
@admin_required
def order_detail(order_id):
    order = db.session.get(Order, order_id)
    if not order:
        flash('Заказ не найден.', 'danger')
        return redirect(url_for('admin.orders_list'))

    if request.method == 'POST':
        new_status = request.form.get('status')
        if new_status and new_status in ORDER_STATUSES:
            order.status = new_status
            db.session.commit()
            flash(f'Статус заказа #{order.order_number} обновлён на «{new_status}».', 'success')
        return redirect(url_for('admin.order_detail', order_id=order_id))

    return render_template('admin_order_detail.html', order=order, statuses=ORDER_STATUSES)


@admin_bp.route('/orders/<int:order_id>/cancel', methods=['POST'])
@login_required
@admin_required
def cancel_order(order_id):
    order = db.session.get(Order, order_id)
    if not order:
        flash('Заказ не найден.', 'danger')
        return redirect(url_for('admin.orders_list'))

    reason = request.form.get('reason', '').strip()
    order.status = 'Отменён'

    if order.user_id:
        msg = f'Ваш заказ #{order.order_number} был отменён администратором.'
        if reason:
            msg += f' Причина: {reason}'
        notification = Notification(user_id=order.user_id, message=msg)
        db.session.add(notification)

    db.session.commit()
    flash(f'Заказ #{order.order_number} отменён, пользователь уведомлён.', 'warning')
    return redirect(url_for('admin.orders_list'))


@admin_bp.route('/add', methods=['GET', 'POST'])
@login_required
@admin_required
def add_component():
    if request.method == 'POST':
        try:
            component = _component_from_form(Component())
        except ValueError as exc:
            flash(str(exc), 'danger')
            return render_template('admin_form.html', component=None, categories=CATEGORY_ORDER), 400
        db.session.add(component)
        db.session.commit()
        flash('Товар добавлен в каталог.', 'success')
        return redirect(url_for('admin.admin_index'))
    return render_template('admin_form.html', component=None, categories=CATEGORY_ORDER)


@admin_bp.route('/edit/<int:component_id>', methods=['GET', 'POST'])
@login_required
@admin_required
def edit_component(component_id):
    component = db.session.get(Component, component_id)
    if not component:
        flash('Товар не найден.', 'danger')
        return redirect(url_for('admin.admin_index'))

    if request.method == 'POST':
        try:
            _component_from_form(component)
        except ValueError as exc:
            flash(str(exc), 'danger')
            return render_template('admin_form.html', component=component, categories=CATEGORY_ORDER), 400
        db.session.commit()
        flash('Изменения сохранены.', 'success')
        return redirect(url_for('admin.admin_index'))
    return render_template('admin_form.html', component=component, categories=CATEGORY_ORDER)


@admin_bp.route('/delete/<int:component_id>')
@login_required
@admin_required
def delete_component(component_id):
    component = db.session.get(Component, component_id)
    if component:
        in_use = any((
            ReadyBuildItem.query.filter_by(component_id=component.id).first(),
            SavedBuildItem.query.filter_by(component_id=component.id).first(),
            BuildDraftItem.query.filter_by(component_id=component.id).first(),
            CartItem.query.filter_by(component_id=component.id).first(),
            OrderItem.query.filter_by(component_id=component.id).first(),
        ))
        if in_use:
            flash('Невозможно удалить товар: он используется в сборках, корзинах или заказах.', 'warning')
            return redirect(url_for('admin.admin_index'))
        db.session.delete(component)
        db.session.commit()
        flash('Товар удалён.', 'warning')
    return redirect(url_for('admin.admin_index'))


def _parse_optional_int(field_name: str, label: str):
    raw = request.form.get(field_name, '').strip()
    if not raw:
        return None
    try:
        value = int(raw)
    except ValueError:
        raise ValueError(f'Поле «{label}» должно быть целым числом.')
    if value < 0:
        raise ValueError(f'Поле «{label}» не может быть отрицательным.')
    return value


def _component_from_form(component: Component) -> Component:
    name = request.form.get('name', '').strip()
    category = request.form.get('category', '').strip()
    brand = request.form.get('brand', '').strip()
    image_url = request.form.get('image_url', '').strip()
    raw_price = request.form.get('price', '').strip()

    if not name or not brand or not image_url:
        raise ValueError('Заполните обязательные поля: название, бренд и URL изображения.')
    if category not in CATEGORY_ORDER:
        raise ValueError('Выбрана некорректная категория.')
    try:
        price = float(raw_price)
    except ValueError:
        raise ValueError('Цена должна быть числом.')
    if not math.isfinite(price) or price < 0:
        raise ValueError('Цена должна быть неотрицательным конечным числом.')

    component.name = name
    component.category = category
    component.brand = brand
    component.model = request.form.get('model', '').strip()
    component.price = price
    component.image_url = image_url
    component.description = request.form.get('description', '').strip()
    component.socket = request.form.get('socket', '').strip() or None
    component.chipset = request.form.get('chipset', '').strip() or None
    component.ram_type = request.form.get('ram_type', '').strip() or None
    component.ram_capacity = _parse_optional_int('ram_capacity', 'Объём RAM')
    component.speed_mhz = _parse_optional_int('speed_mhz', 'Частота')
    component.storage_type = request.form.get('storage_type', '').strip() or None
    component.storage_capacity = _parse_optional_int('storage_capacity', 'Объём накопителя')
    component.wattage = _parse_optional_int('wattage', 'Мощность')
    component.form_factor = request.form.get('form_factor', '').strip() or None
    component.gpu_memory = _parse_optional_int('gpu_memory', 'Память GPU')
    component.tdp = _parse_optional_int('tdp', 'TDP')
    component.source_name = request.form.get('source_name', '').strip() or 'Локальный каталог'
    component.source_url = request.form.get('source_url', '').strip() or None
    return component
