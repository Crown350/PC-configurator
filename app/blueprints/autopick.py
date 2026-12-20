from __future__ import annotations

import math
from flask import Blueprint, render_template, request, redirect, url_for, flash, session
from flask_login import current_user, login_required

from app.models import db, BuildDraftItem, Component
from app.services.autopicker import (
    recommend_build,
    PROFILE_LABELS,
    PRIORITY_LABELS,
    RESOLUTION_LABELS,
    PLATFORM_LABELS,
)


autopick_bp = Blueprint('autopick', __name__, url_prefix='/autopick')


def _selected_components_key() -> str:
    if current_user.is_authenticated:
        return f'selected_components_{current_user.id}'
    return 'selected_components_guest'


@autopick_bp.route('/', methods=['GET', 'POST'])
def index():
    result = None
    form = {
        'budget': request.values.get('budget', 90000),
        'profile': request.values.get('profile', 'gaming'),
        'priority': request.values.get('priority', 'balance'),
        'resolution': request.values.get('resolution', '1080p'),
        'platform': request.values.get('platform', 'any'),
    }

    if request.method == 'POST':
        try:
            budget = float(form['budget'])
        except (TypeError, ValueError):
            flash('Введите корректный бюджет.', 'danger')
            return redirect(url_for('autopick.index'))

        if not math.isfinite(budget) or budget <= 0:
            flash('Бюджет должен быть положительным конечным числом.', 'danger')
            return redirect(url_for('autopick.index'))

        result = recommend_build(
            budget=budget,
            profile=form['profile'],
            priority=form['priority'],
            resolution=form['resolution'],
            platform=form['platform'],
        )
        if not result:
            flash('Не удалось подобрать сборку по заданным параметрам.', 'warning')
        elif not result.is_ok:
            flash('Сборка подобрана, но требует дополнительной проверки совместимости.', 'warning')

    return render_template(
        'autopick.html',
        result=result,
        form=form,
        profile_labels=PROFILE_LABELS,
        priority_labels=PRIORITY_LABELS,
        resolution_labels=RESOLUTION_LABELS,
        platform_labels=PLATFORM_LABELS,
    )


@autopick_bp.route('/apply', methods=['POST'])
@login_required
def apply_result():
    try:
        component_ids = {
            'cpu': int(request.form['cpu_id']),
            'motherboard': int(request.form['motherboard_id']),
            'ram': int(request.form['ram_id']),
            'gpu': int(request.form['gpu_id']),
            'storage': int(request.form['storage_id']),
            'psu': int(request.form['psu_id']),
            'case': int(request.form['case_id']),
        }
    except (KeyError, TypeError, ValueError):
        flash('Не удалось применить конфигурацию.', 'danger')
        return redirect(url_for('autopick.index'))

    for category, component_id in component_ids.items():
        component = db.session.get(Component, component_id)
        if not component or component.category != category:
            flash('Один из выбранных компонентов не найден или не соответствует категории.', 'danger')
            return redirect(url_for('autopick.index'))

    BuildDraftItem.query.filter_by(user_id=current_user.id).delete()
    for category, component_id in component_ids.items():
        db.session.add(BuildDraftItem(user_id=current_user.id, category=category, component_id=component_id))
    db.session.commit()

    session[f'autopick_last_result_{current_user.id}'] = component_ids
    session.modified = True
    flash('Автоподбор применён. Сборка загружена в конфигуратор.', 'success')
    return redirect(url_for('builder.builder_home'))
