
from app.models import Component
from app.constants import CATEGORY_ORDER, CATEGORY_LABELS

REQUIRED_CATEGORIES = CATEGORY_ORDER


def calculate_total(selected_components: dict) -> float:
    return round(sum(item.price for item in selected_components.values() if item), 2)


def find_compatible_options(selected_components: dict, target_category: str):
    query = Component.query.filter_by(category=target_category)

    cpu = selected_components.get('cpu')
    motherboard = selected_components.get('motherboard')
    ram = selected_components.get('ram')
    psu = selected_components.get('psu')
    gpu = selected_components.get('gpu')

    if target_category == 'motherboard' and cpu and cpu.socket:
        query = query.filter_by(socket=cpu.socket)

    if target_category == 'cpu' and motherboard and motherboard.socket:
        query = query.filter_by(socket=motherboard.socket)

    if target_category == 'ram' and motherboard and motherboard.ram_type:
        query = query.filter_by(ram_type=motherboard.ram_type)

    if target_category == 'gpu' and psu and psu.wattage:
        query = query.filter((Component.tdp.is_(None)) | (Component.tdp <= psu.wattage - 250))

    if target_category == 'psu' and gpu and gpu.tdp:
        query = query.filter((Component.wattage.is_(None)) | (Component.wattage >= gpu.tdp + 250))

    if target_category == 'motherboard' and ram and ram.ram_type:
        query = query.filter_by(ram_type=ram.ram_type)

    if target_category == 'case' and motherboard and motherboard.form_factor:
        query = query.filter((Component.form_factor == motherboard.form_factor) | (Component.form_factor == 'ATX'))

    return query.order_by(Component.price.asc(), Component.name.asc()).all()


def check_compatibility(selected_components: dict):
    issues = []

    cpu = selected_components.get('cpu')
    motherboard = selected_components.get('motherboard')
    ram = selected_components.get('ram')
    gpu = selected_components.get('gpu')
    psu = selected_components.get('psu')
    pc_case = selected_components.get('case')

    for category in REQUIRED_CATEGORIES:
        if not selected_components.get(category):
            issues.append(f'Не выбран обязательный компонент: {CATEGORY_LABELS[category]}.')

    if cpu and motherboard and cpu.socket and motherboard.socket and cpu.socket != motherboard.socket:
        issues.append('Сокет процессора не совпадает с сокетом материнской платы.')

    if motherboard and ram and motherboard.ram_type and ram.ram_type and motherboard.ram_type != ram.ram_type:
        issues.append('Тип оперативной памяти не поддерживается материнской платой.')

    if gpu and psu and gpu.tdp and psu.wattage and psu.wattage < gpu.tdp + 250:
        issues.append('Мощности блока питания недостаточно для выбранной видеокарты и системы в целом.')

    if motherboard and pc_case and motherboard.form_factor and pc_case.form_factor and pc_case.form_factor not in [motherboard.form_factor, 'ATX']:
        issues.append('Форм-фактор корпуса не подходит под материнскую плату.')

    if not issues:
        return True, ['Конфигурация совместима.']
    return False, issues
