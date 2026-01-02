from typing import Dict

# Template for the Product Page
PRODUCT_PAGE_TEMPLATE = {
    "meta": {
        "title": "{product_name} - Official Product Page",
        "description": "Discover {product_name}, formulated with {concentration} for {skin_type} skin."
    },
    "header": {
        "product_name": "{product_name}",
        "tagline": "Radiant skin with {key_ingredients}"
    },
    "details": {
        "price": "{formatted_price}",
        "available_skin_types": "{skin_type}",
        "ingredients_list": "{key_ingredients}"
    },
    "benefits_section": {
        "title": "Why You'll Love It",
        "items": "{benefits_list}" # Expecting a list here
    },
    "usage_section": "{usage_guide}", # Expecting a dict
    "safety_info": "{safety_warning}"
}

# Template for the FAQ Page
FAQ_PAGE_TEMPLATE = {
    "title": "Frequently Asked Questions about {product_name}",
    "faqs": [] # To be populated with list of {question, answer, category}
}

# Template for the Comparison Page
COMPARISON_PAGE_TEMPLATE = {
    "title": "{product_a_name} vs {product_b_name}: Which is right for you?",
    "summary": "{comparison_summary}",
    "comparison_table": {
        "price_comparison": "{price_verdict}",
        "ingredient_comparison": "{ingredient_verdict}",
        "suitability_comparison": "{suitability_verdict}"
    },
    "products": [
        # Product A details
        # Product B details
    ]
}
