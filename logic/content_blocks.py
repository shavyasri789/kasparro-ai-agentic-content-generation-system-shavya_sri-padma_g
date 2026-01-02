from typing import Dict, List

def format_price_inr(price: int) -> str:
    """Formats price in INR currency."""
    return f"₹{price}"

def extract_key_benefits(benefits_str: str) -> List[str]:
    """Splits benefits string into a list."""
    return [b.strip() for b in benefits_str.split(',')]

def generate_usage_guide(how_to_use: str) -> Dict[str, str]:
    """Structures usage instructions."""
    return {
        "title": "How to Use",
        "instructions": how_to_use,
        "tip": "Consistency is key for best results."
    }

def generate_safety_warning(side_effects: str, skin_type: str) -> str:
    """Generates a safety warning based on side effects."""
    return f"Caution: {side_effects}. Recommended for {skin_type} skin types only if patch tested."

def compare_prices(product_a: Dict, product_b: Dict) -> str:
    """Compares prices of two products."""
    price_a = product_a['price']
    price_b = product_b['price']
    diff = price_a - price_b
    if diff < 0:
        return f"{product_a.get('product_name', product_a.get('name'))} is ₹{abs(diff)} cheaper than {product_b.get('name', product_b.get('product_name'))}."
    elif diff > 0:
        return f"{product_a.get('product_name', product_a.get('name'))} is ₹{diff} more expensive than {product_b.get('name', product_b.get('product_name'))}."
    else:
        return "Both products are priced the same."
