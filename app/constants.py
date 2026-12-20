CATEGORY_LABELS = {
    'cpu': 'Процессор',
    'gpu': 'Видеокарта',
    'motherboard': 'Материнская плата',
    'ram': 'Оперативная память',
    'storage': 'Накопитель',
    'psu': 'Блок питания',
    'case': 'Корпус',
}

CATEGORY_ORDER = ['cpu', 'motherboard', 'ram', 'gpu', 'storage', 'psu', 'case']

READY_BUILD_IMAGES = {
    'office': '/static/images/generated/builds/ready_office_1.svg',
    'gaming': '/static/images/generated/builds/ready_gaming_1.svg',
    'am5': '/static/images/generated/builds/ready_am5_1.svg',
    'workstation': '/static/images/generated/builds/ready_workstation_1.svg',
}

ORDER_STATUSES = ['Создан', 'Подтверждён', 'В обработке', 'Отправлен', 'Доставлен', 'Отменён']
