
MIN_PEOPLE = 2
MAX_PEOPLE = 6
MIN_ORDER_SAR = 100

def can_create(people: int, total_sar: int) -> bool:
    
    if people < MIN_PEOPLE or people > MAX_PEOPLE:
        return False
    return total_sar >= MIN_ORDER_SAR


def person_share(items_sar: int, delivery_sar: int, people: int) -> float:
    
    return items_sar + delivery_sar / people


def order_status(total_sar: int) -> str:
    if total_sar < MIN_ORDER_SAR:
        return "on_hold"
    return "ready"
