
from functools import wraps
from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user
from app.models import db, Component, ReadyBuild, ReadyBuildItem, Order, Notification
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
        component = _component_from_form(Component())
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
        _component_from_form(component)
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
        db.session.delete(component)
        db.session.commit()
        flash('Товар удалён.', 'warning')
    return redirect(url_for('admin.admin_index'))


def _component_from_form(component: Component) -> Component:
    component.name = request.form['name']
    component.category = request.form['category']
    component.brand = request.form['brand']
    component.model = request.form.get('model', '')
    component.price = float(request.form['price'])
    component.image_url = request.form['image_url']
    component.description = request.form.get('description', '')
    component.socket = request.form.get('socket') or None
    component.chipset = request.form.get('chipset') or None
    component.ram_type = request.form.get('ram_type') or None
    component.ram_capacity = int(request.form['ram_capacity']) if request.form.get('ram_capacity') else None
    component.speed_mhz = int(request.form['speed_mhz']) if request.form.get('speed_mhz') else None
    component.storage_type = request.form.get('storage_type') or None
    component.storage_capacity = int(request.form['storage_capacity']) if request.form.get('storage_capacity') else None
    component.wattage = int(request.form['wattage']) if request.form.get('wattage') else None
    component.form_factor = request.form.get('form_factor') or None
    component.gpu_memory = int(request.form['gpu_memory']) if request.form.get('gpu_memory') else None
    component.tdp = int(request.form['tdp']) if request.form.get('tdp') else None
    component.source_name = request.form.get('source_name', 'Локальный каталог')
    component.source_url = request.form.get('source_url') or None
    return component
