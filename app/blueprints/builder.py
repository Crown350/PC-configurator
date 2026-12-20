from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from flask_login import login_required, current_user
from app.models import db, Component, SavedBuild, SavedBuildItem, BuildDraftItem
from app.services.compatibility import calculate_total, check_compatibility, find_compatible_options
from app.constants import CATEGORY_ORDER, CATEGORY_LABELS

builder_bp = Blueprint('builder', __name__, url_prefix='/builder')
CATEGORIES = CATEGORY_ORDER


def _selected_components_key() -> str:
    if current_user.is_authenticated:
        return f'selected_components_{current_user.id}'
    return 'selected_components_guest'


def _get_selected_ids() -> dict:
    if current_user.is_authenticated:
        draft_items = BuildDraftItem.query.filter_by(user_id=current_user.id).all()
        return {item.category: item.component_id for item in draft_items}
    return session.get(_selected_components_key(), {})


def _save_selected_component(category: str, component_id: int) -> None:
    if current_user.is_authenticated:
        draft_item = BuildDraftItem.query.filter_by(user_id=current_user.id, category=category).first()
        if draft_item:
            draft_item.component_id = component_id
        else:
            db.session.add(BuildDraftItem(user_id=current_user.id, category=category, component_id=component_id))
        db.session.commit()
    else:
        key = _selected_components_key()
        session.setdefault(key, {})
        session[key][category] = component_id
        session.modified = True


def _get_selected_components():
    selected_ids = _get_selected_ids()
    result = {}
    for category in CATEGORIES:
        component_id = selected_ids.get(category)
        result[category] = db.session.get(Component, component_id) if component_id else None
    return result


@builder_bp.route('/', methods=['GET', 'POST'])
def builder_home():
    if request.method == 'POST':
        category = request.form.get('category', '').strip()
        raw_component_id = request.form.get('component_id', '')
        try:
            component_id = int(raw_component_id)
        except (TypeError, ValueError):
            flash('Некорректный идентификатор компонента.', 'danger')
            return redirect(url_for('builder.builder_home'))

        if category not in CATEGORY_ORDER:
            flash('Некорректная категория компонента.', 'danger')
            return redirect(url_for('builder.builder_home'))

        component = db.session.get(Component, component_id)
        if not component or component.category != category:
            flash('Выбранный компонент не найден в указанной категории.', 'danger')
            return redirect(url_for('builder.builder_home'))

        _save_selected_component(category, component_id)
        flash(f'Компонент «{CATEGORY_LABELS[category]}» добавлен в сборку.', 'success')
        return redirect(url_for('builder.builder_home'))

    selected = _get_selected_components()
    options = {category: find_compatible_options(selected, category) for category in CATEGORIES}
    total = calculate_total(selected)
    is_ok, messages = check_compatibility(selected)
    return render_template('builder.html', selected=selected, options=options, total=total, is_ok=is_ok, messages=messages, categories=CATEGORIES)


@builder_bp.route('/result')
def builder_result():
    selected = _get_selected_components()
    total = calculate_total(selected)
    is_ok, messages = check_compatibility(selected)
    return render_template('build_result.html', selected=selected, total=total, is_ok=is_ok, messages=messages, categories=CATEGORIES)


@builder_bp.route('/reset')
def builder_reset():
    if current_user.is_authenticated:
        BuildDraftItem.query.filter_by(user_id=current_user.id).delete()
        db.session.commit()
    else:
        session.pop(_selected_components_key(), None)
        session.modified = True
    flash('Текущая сборка очищена.', 'warning')
    return redirect(url_for('builder.builder_home'))


@builder_bp.route('/save', methods=['POST'])
@login_required
def save_build():
    selected = _get_selected_components()
    total = calculate_total(selected)
    is_ok, messages = check_compatibility(selected)

    build_name = request.form.get('build_name', 'Моя сборка').strip()
    build = SavedBuild(name=build_name, total_price=total, compatibility_note='; '.join(messages), user_id=current_user.id)
    db.session.add(build)
    db.session.flush()

    for category, component in selected.items():
        if component:
            db.session.add(SavedBuildItem(build_id=build.id, component_id=component.id, category=category))

    db.session.commit()
    flash('Сборка сохранена в личном кабинете.', 'success')
    return redirect(url_for('account.profile'))
