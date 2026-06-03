from __future__ import annotations

from dataclasses import dataclass

from app.models import Component
from app.services.compatibility import calculate_total, check_compatibility

CATEGORY_ORDER = ['cpu', 'motherboard', 'ram', 'gpu', 'storage', 'psu', 'case']

PROFILE_LABELS = {
    'office': 'Офис / учёба',
    'home': 'Дом / универсальный',
    'gaming': 'Игры',
    'creator': 'Монтаж / 3D / работа',
    'streaming': 'Игры + стриминг',
}

PRIORITY_LABELS = {
    'balance': 'Баланс',
    'performance': 'Максимум мощности',
    'upgrade': 'Запас под апгрейд',
    'silence': 'Тише и холоднее',
    'value': 'Лучшая цена/производительность',
}

RESOLUTION_LABELS = {
    'none': 'Не важно',
    '1080p': 'Full HD',
    '1440p': '2K / 1440p',
    '4k': '4K',
}

PLATFORM_LABELS = {
    'any': 'Любая',
    'am4': 'AMD AM4',
    'am5': 'AMD AM5',
    'lga1700': 'Intel LGA1700',
}


@dataclass
class AutopickResult:
    components: dict[str, Component]
    total: float
    is_ok: bool
    messages: list[str]
    profile: str
    priority: str
    resolution: str
    platform: str
    budget: float
    explanation: list[str]
    score: float


def _all(category: str) -> list[Component]:
    return Component.query.filter_by(category=category).order_by(Component.price.asc()).all()


def _socket_matches(component: Component, platform: str) -> bool:
    if platform == 'any':
        return True
    socket = (component.socket or '').lower()
    return {
        'am4': socket == 'am4',
        'am5': socket == 'am5',
        'lga1700': socket == 'lga1700',
    }.get(platform, True)


def _filter_cpu(platform: str) -> list[Component]:
    cpus = [c for c in _all('cpu') if _socket_matches(c, platform)]
    return cpus or _all('cpu')


def _closest_price(items: list[Component], target: float, tolerance: float = 0.45, top_n: int = 10) -> list[Component]:
    if not items:
        return []
    lower = target * (1 - tolerance)
    upper = target * (1 + tolerance)
    filtered = [i for i in items if lower <= i.price <= upper]
    pool = filtered or items
    return sorted(pool, key=lambda x: abs(x.price - target))[:top_n]


def _select_motherboards(cpu: Component, priority: str, target_price: float) -> list[Component]:
    boards = [m for m in _all('motherboard') if m.socket == cpu.socket]
    if priority == 'upgrade':
        boards = [m for m in boards if (m.ram_type == 'DDR5' or (m.chipset or '').startswith('Z') or (m.chipset or '').startswith('B6'))] or boards
    elif priority == 'value':
        boards = sorted(boards, key=lambda x: x.price)
    return _closest_price(boards, target_price)


def _select_ram(board: Component, profile: str, priority: str, target_price: float) -> list[Component]:
    ram = [r for r in _all('ram') if r.ram_type == board.ram_type]
    if profile == 'office':
        ram = [r for r in ram if (r.ram_capacity or 0) <= 16] or ram
    elif profile in {'home', 'gaming'}:
        ram = [r for r in ram if (r.ram_capacity or 0) >= 16] or ram
    else:
        ram = [r for r in ram if (r.ram_capacity or 0) >= 32] or ram

    if priority == 'upgrade':
        ram = sorted(ram, key=lambda x: ((x.ram_capacity or 0), (x.speed_mhz or 0), -x.price), reverse=True)
    elif priority == 'silence':
        ram = sorted(ram, key=lambda x: x.price)
    return _closest_price(ram, target_price)


def _select_gpu(profile: str, resolution: str, priority: str, target_price: float) -> list[Component]:
    gpus = _all('gpu')
    if profile == 'office':
        gpus = [g for g in gpus if g.price <= 35000] or gpus[:20]
    elif profile == 'home':
        gpus = [g for g in gpus if g.price <= 50000] or gpus
    elif profile == 'gaming':
        if resolution == '1080p':
            gpus = [g for g in gpus if g.price <= 55000] or gpus
        elif resolution == '1440p':
            gpus = [g for g in gpus if 35000 <= g.price <= 90000] or gpus
        elif resolution == '4k':
            gpus = [g for g in gpus if g.price >= 70000] or gpus
    elif profile in {'creator', 'streaming'}:
        gpus = [g for g in gpus if (g.gpu_memory or 0) >= 8 and g.price >= 30000] or gpus

    if priority == 'silence':
        gpus = sorted(gpus, key=lambda x: ((x.tdp or 999), x.price))
    elif priority == 'performance':
        gpus = sorted(gpus, key=lambda x: ((x.gpu_memory or 0), x.price), reverse=True)
    elif priority == 'value':
        gpus = sorted(gpus, key=lambda x: ((x.gpu_memory or 1) / max(x.price, 1)), reverse=True)
    return _closest_price(gpus, target_price, tolerance=0.55)


def _select_storage(profile: str, priority: str, target_price: float) -> list[Component]:
    items = _all('storage')
    if profile in {'creator', 'streaming'}:
        items = [s for s in items if (s.storage_capacity or 0) >= 1000] or items
    if priority == 'performance':
        items = [s for s in items if s.storage_type == 'NVMe SSD'] or items
    elif priority == 'value':
        items = sorted(items, key=lambda x: x.price)
    return _closest_price(items, target_price)


def _select_psu(gpu: Component, priority: str, target_price: float) -> list[Component]:
    required = (gpu.tdp or 180) + 250
    psus = [p for p in _all('psu') if (p.wattage or 0) >= required]
    if priority == 'upgrade':
        psus = [p for p in psus if (p.wattage or 0) >= required + 100] or psus
    elif priority == 'silence':
        psus = sorted(psus, key=lambda x: ((x.wattage or 0), x.price))
    return _closest_price(psus, target_price)


def _select_case(board: Component, priority: str, target_price: float) -> list[Component]:
    cases = [c for c in _all('case') if c.form_factor in {board.form_factor, 'ATX'}]
    if priority == 'silence':
        cases = sorted(cases, key=lambda x: x.price)
    return _closest_price(cases, target_price)


def _allocation(profile: str, budget: float) -> dict[str, float]:
    tables = {
        'office': {'cpu': 0.22, 'motherboard': 0.15, 'ram': 0.10, 'gpu': 0.18, 'storage': 0.10, 'psu': 0.10, 'case': 0.08},
        'home': {'cpu': 0.20, 'motherboard': 0.14, 'ram': 0.11, 'gpu': 0.24, 'storage': 0.10, 'psu': 0.10, 'case': 0.08},
        'gaming': {'cpu': 0.20, 'motherboard': 0.12, 'ram': 0.10, 'gpu': 0.38, 'storage': 0.08, 'psu': 0.08, 'case': 0.06},
        'creator': {'cpu': 0.24, 'motherboard': 0.14, 'ram': 0.15, 'gpu': 0.24, 'storage': 0.10, 'psu': 0.08, 'case': 0.05},
        'streaming': {'cpu': 0.23, 'motherboard': 0.13, 'ram': 0.13, 'gpu': 0.28, 'storage': 0.09, 'psu': 0.09, 'case': 0.05},
    }
    alloc = tables.get(profile, tables['home'])
    return {k: budget * v for k, v in alloc.items()}


def _build_score(build: dict[str, Component], budget: float, profile: str, priority: str, resolution: str, platform: str) -> float:
    total = calculate_total(build)
    if total > budget:
        return -999999.0

    score = 1000.0
    score += max(0, 120 - abs(budget - total) * 0.01)

    cpu = build['cpu']
    gpu = build['gpu']
    ram = build['ram']
    storage = build['storage']
    psu = build['psu']
    motherboard = build['motherboard']

    score += (ram.ram_capacity or 0) * 4
    score += (storage.storage_capacity or 0) / 80
    score += (gpu.gpu_memory or 0) * 10
    score += max(0, (psu.wattage or 0) - ((gpu.tdp or 180) + 250)) * 0.2

    if profile in {'creator', 'streaming'}:
        score += cpu.price * 0.015
        score += (ram.ram_capacity or 0) * 8
    elif profile == 'gaming':
        score += gpu.price * 0.02
        score += (gpu.gpu_memory or 0) * 14
        if resolution == '4k':
            score += gpu.price * 0.02
        elif resolution == '1440p':
            score += gpu.price * 0.01
    else:
        score += cpu.price * 0.01
        score += gpu.price * 0.006

    if priority == 'performance':
        score += cpu.price * 0.01 + gpu.price * 0.015
    elif priority == 'value':
        score += 160 - max(0, budget - total) * 0.004
    elif priority == 'silence':
        score -= (cpu.tdp or 65) * 0.8
        score -= (gpu.tdp or 150) * 0.5
    elif priority == 'upgrade':
        if motherboard.ram_type == 'DDR5':
            score += 90
        if motherboard.socket in {'AM5', 'LGA1700'}:
            score += 70
        if (psu.wattage or 0) >= ((gpu.tdp or 180) + 350):
            score += 40

    if platform != 'any' and _socket_matches(cpu, platform):
        score += 50
    return round(score, 2)


def _build_explanation(build: dict[str, Component], budget: float, profile: str, priority: str, resolution: str) -> list[str]:
    total = calculate_total(build)
    cpu = build['cpu']
    gpu = build['gpu']
    ram = build['ram']
    storage = build['storage']
    psu = build['psu']
    motherboard = build['motherboard']
    explanation = [
        f'Итог {total:.0f} ₽ при лимите {budget:.0f} ₽.',
        f'Процессор {cpu.model or cpu.name} и плата {motherboard.model or motherboard.name} подобраны под сокет {motherboard.socket}.',
        f'ОЗУ: {ram.ram_capacity or 0} ГБ {ram.ram_type or ""}. Накопитель: {storage.storage_capacity or 0} ГБ ({storage.storage_type or ""}).',
        f'Видеокарта с {gpu.gpu_memory or 0} ГБ VRAM и блок питания {psu.wattage or 0} Вт оставляют запас по питанию.',
    ]
    if profile == 'gaming':
        explanation.append('Приоритет смещён в сторону видеокарты, чтобы конфигурация лучше соответствовала игровому сценарию.')
    if profile in {'creator', 'streaming'}:
        explanation.append('Усилены процессор и объём памяти, чтобы сборка уверенно справлялась с монтажом, стримингом и многозадачностью.')
    if priority == 'upgrade':
        explanation.append('Выбрана более современная платформа и увеличен запас по БП для будущего апгрейда.')
    elif priority == 'silence':
        explanation.append('Подбор смещён в сторону более холодных комплектующих и умеренного энергопотребления.')
    elif priority == 'value':
        explanation.append('Алгоритм старался сохранить лучшее соотношение цены и производительности в рамках бюджета.')
    if resolution != 'none':
        explanation.append(f'Сценарий вывода: {RESOLUTION_LABELS[resolution]}.')
    return explanation


def recommend_build(budget: float, profile: str = 'home', priority: str = 'balance', resolution: str = 'none', platform: str = 'any') -> AutopickResult | None:
    budget = max(30000, float(budget))
    alloc = _allocation(profile, budget)
    best: AutopickResult | None = None

    cpu_candidates = _closest_price([c for c in _filter_cpu(platform) if c.price <= budget * 0.45], alloc['cpu'], tolerance=0.55, top_n=6)
    gpu_candidates = _select_gpu(profile, resolution, priority, alloc['gpu'])[:6]
    storage_candidates = _select_storage(profile, priority, alloc['storage'])[:4]

    if not cpu_candidates or not gpu_candidates or not storage_candidates:
        return None

    for cpu in cpu_candidates:
        if cpu.price >= budget:
            continue
        board_candidates = _select_motherboards(cpu, priority, alloc['motherboard'])[:5]
        if not board_candidates:
            continue

        for motherboard in board_candidates:
            partial_cpu_board = cpu.price + motherboard.price
            if partial_cpu_board >= budget:
                continue

            ram_candidates = _select_ram(motherboard, profile, priority, alloc['ram'])[:4]
            case_candidates = _select_case(motherboard, priority, alloc['case'])[:4]
            if not ram_candidates or not case_candidates:
                continue

            for ram in ram_candidates:
                partial_core = partial_cpu_board + ram.price
                if partial_core >= budget:
                    continue

                for gpu in gpu_candidates:
                    partial_with_gpu = partial_core + gpu.price
                    if partial_with_gpu >= budget:
                        continue

                    psu_candidates = _select_psu(gpu, priority, alloc['psu'])[:4]
                    if not psu_candidates:
                        continue

                    for storage in storage_candidates:
                        partial_with_storage = partial_with_gpu + storage.price
                        if partial_with_storage >= budget:
                            continue

                        for psu in psu_candidates:
                            partial_with_psu = partial_with_storage + psu.price
                            if partial_with_psu >= budget:
                                continue

                            for case in case_candidates:
                                build = {
                                    'cpu': cpu,
                                    'motherboard': motherboard,
                                    'ram': ram,
                                    'gpu': gpu,
                                    'storage': storage,
                                    'psu': psu,
                                    'case': case,
                                }
                                total = calculate_total(build)
                                if total > budget:
                                    continue

                                is_ok, messages = check_compatibility(build)
                                score = _build_score(build, budget, profile, priority, resolution, platform)
                                if not is_ok:
                                    score -= 250

                                result = AutopickResult(
                                    components=build,
                                    total=total,
                                    is_ok=is_ok,
                                    messages=messages,
                                    profile=profile,
                                    priority=priority,
                                    resolution=resolution,
                                    platform=platform,
                                    budget=budget,
                                    explanation=_build_explanation(build, budget, profile, priority, resolution),
                                    score=score,
                                )
                                if best is None or result.score > best.score:
                                    best = result

    return best
