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

CATEGORY_IMAGES = {
    'cpu': '/static/images/generated/components/category_cpu.svg',
    'gpu': '/static/images/generated/components/category_gpu.svg',
    'motherboard': '/static/images/generated/components/category_motherboard.svg',
    'ram': '/static/images/generated/components/category_ram.svg',
    'storage': '/static/images/generated/components/category_storage.svg',
    'psu': '/static/images/generated/components/category_psu.svg',
    'case': '/static/images/generated/components/category_case.svg',
}

READY_BUILD_IMAGES = {
    'office': '/static/images/generated/builds/ready_office_1.svg',
    'gaming': '/static/images/generated/builds/ready_gaming_1.svg',
    'am5': '/static/images/generated/builds/ready_am5_1.svg',
    'workstation': '/static/images/generated/builds/ready_workstation_1.svg',
}

ORDER_STATUSES = ['Создан', 'Подтверждён', 'В обработке', 'Отправлен', 'Доставлен', 'Отменён']
