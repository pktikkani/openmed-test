from openmed import list_models, get_all_models, list_model_categories, get_model_info

# List all available models
print("=" * 60)
print("ALL AVAILABLE MODELS:")
print("=" * 60)
models = list_models()
for model in models:
    print(f"  - {model}")

print("\n" + "=" * 60)
print("MODEL CATEGORIES:")
print("=" * 60)
categories = list_model_categories()
for category in categories:
    print(f"  - {category}")

# Get models for each category
print("\n" + "=" * 60)
print("MODELS BY CATEGORY:")
print("=" * 60)
from openmed import get_models_by_category
for category in categories:
    print(f"\n{category}:")
    models_in_cat = get_models_by_category(category)
    for model in models_in_cat:
        print(f"  - {model}")

# Try to get info about the models you've been using
print("\n" + "=" * 60)
print("INFO FOR SPECIFIC MODELS:")
print("=" * 60)