from openmed import list_models, list_model_categories, get_models_by_category, get_model_info
import json
from collections import defaultdict
from pathlib import Path


def generate_comprehensive_model_mapping():
    """Generate a complete mapping of all OpenMed models with detailed information"""

    print("Fetching all OpenMed models from HuggingFace...")

    # Get all models
    all_models = list_models()
    total_models = len(all_models)

    print(f"\nFound {total_models} total models")

    # Get categories
    categories = list_model_categories()
    print(f"Found {len(categories)} categories: {categories}")

    # Organize models by category
    models_by_category = defaultdict(list)

    # Also organize by architecture and size for better analysis
    models_by_architecture = defaultdict(list)
    models_by_size = defaultdict(list)

    print("\nAnalyzing models...")

    for i, model in enumerate(all_models, 1):
        if i % 50 == 0:
            print(f"  Processed {i}/{total_models} models...")

        try:
            # Get model info
            info = get_model_info(model)

            # Extract model components from name
            # Format: OpenMed/OpenMed-NER-[Category]Detect-[Architecture]-[Size]M
            # or: OpenMed/OpenMed-PII-[Architecture]-[Size]M-v1
            # or: OpenMed/OpenMed-ZeroShot-NER-[Category]-[Size]-[Params]M

            parts = model.split('/')[-1].split('-')

            model_data = {
                'full_name': model,
                'short_name': model.split('/')[-1],
                'entity_types': info.entity_types if hasattr(info, 'entity_types') else [],
                'recommended_confidence': info.recommended_confidence if hasattr(info,
                                                                                 'recommended_confidence') else None,
                'architecture': None,
                'size': None,
                'type': None  # NER, PII, ZeroShot
            }

            # Determine model type
            if 'PII' in model:
                model_data['type'] = 'PII'
                models_by_category['Privacy'].append(model_data)
            elif 'ZeroShot' in model:
                model_data['type'] = 'ZeroShot'
                # Extract category from ZeroShot models
                for cat in categories:
                    if cat.lower() in model.lower():
                        models_by_category[cat].append(model_data)
                        break
                    else:
                        model_data['type'] = 'NER'
                        # Extract category for NER models (mutually exclusive)
                        categorized = False
                        # Priority order for category assignment
                        priority_cats = ['Disease', 'Pharmaceutical', 'Oncology', 'Anatomy',
                                         'Genomics', 'Chemical', 'Species', 'Protein', 'Pathology',
                                         'Hematology', 'Organism', 'DNA']
                        for cat in priority_cats:
                            if cat.lower() in model.lower() or f"{cat}Detect" in model:
                                models_by_category[cat].append(model_data)
                                categorized = True
                                break

                        if not categorized:
                            models_by_category['Uncategorized'].append(model_data)

            # Extract architecture (e.g., SuperClinical, TinyMed, BigMed, ElectraMed)
            for part in parts:
                if any(arch in part for arch in ['SuperClinical', 'SuperMedical', 'TinyMed', 'BigMed',
                                                 'ElectraMed', 'MultiMed', 'SmallMed', 'MediumMed',
                                                 'LargeMed', 'XLargeMed', 'Small', 'Medium', 'Large', 'Base']):
                    model_data['architecture'] = part
                    models_by_architecture[part].append(model_data)

            # Extract size (e.g., 434M, 125M, 560M)
            for part in parts:
                if 'M' in part and any(c.isdigit() for c in part):
                    model_data['size'] = part
                    models_by_size[part].append(model_data)

        except Exception as e:
            print(f"  Warning: Could not get info for {model}: {e}")
            # Add basic info even if get_model_info fails
            model_data = {
                'full_name': model,
                'short_name': model.split('/')[-1],
                'entity_types': [],
                'recommended_confidence': None,
                'architecture': 'Unknown',
                'size': 'Unknown',
                'type': 'Unknown'
            }
            models_by_category['Uncategorized'].append(model_data)

    print(f"\nCompleted analysis of {total_models} models")

    # Generate comprehensive documentation
    doc_lines = [
        "# OpenMed Complete Model Mapping",
        "",
        f"**Total Models**: {total_models}",
        f"**Last Updated**: January 21, 2026",
        f"**Source**: HuggingFace OpenMed Collection",
        "",
        "## Table of Contents",
        "1. [Summary Statistics](#summary-statistics)",
        "2. [Models by Category](#models-by-category)",
        "3. [Models by Architecture](#models-by-architecture)",
        "4. [Models by Size](#models-by-size)",
        "5. [Quick Reference Table](#quick-reference-table)",
        "",
        "---",
        "",
        "## Summary Statistics",
        ""
    ]

    # Add statistics
    doc_lines.append(f"- **Total Models**: {total_models}")
    doc_lines.append(f"- **Categories**: {len([k for k in models_by_category.keys() if k != 'Uncategorized'])}")
    doc_lines.append(f"- **Architectures**: {len(models_by_architecture)}")
    doc_lines.append(f"- **Size Variants**: {len(models_by_size)}")
    doc_lines.append("")

    # Category breakdown
    doc_lines.append("### Models per Category")
    doc_lines.append("")
    for category in sorted(models_by_category.keys()):
        count = len(models_by_category[category])
        doc_lines.append(f"- **{category}**: {count} models")
    doc_lines.append("")

    # Architecture breakdown
    doc_lines.append("### Models per Architecture")
    doc_lines.append("")
    for arch in sorted(models_by_architecture.keys(), key=lambda x: len(models_by_architecture[x]), reverse=True):
        count = len(models_by_architecture[arch])
        doc_lines.append(f"- **{arch}**: {count} models")
    doc_lines.append("")

    # Size breakdown
    doc_lines.append("### Models per Size")
    doc_lines.append("")
    for size in sorted(models_by_size.keys(),
                       key=lambda x: int(x.replace('M', '')) if x.replace('M', '').isdigit() else 0):
        count = len(models_by_size[size])
        doc_lines.append(f"- **{size}**: {count} models")
    doc_lines.append("")

    doc_lines.append("---")
    doc_lines.append("")

    # Detailed category listings
    doc_lines.append("## Models by Category")
    doc_lines.append("")

    for category in sorted(models_by_category.keys()):
        models = models_by_category[category]
        doc_lines.append(f"### {category} ({len(models)} models)")
        doc_lines.append("")

        # Group by type within category
        ner_models = [m for m in models if m['type'] == 'NER']
        zeroshot_models = [m for m in models if m['type'] == 'ZeroShot']
        pii_models = [m for m in models if m['type'] == 'PII']

        if ner_models:
            doc_lines.append("#### Standard NER Models")
            doc_lines.append("")
            for model in sorted(ner_models, key=lambda x: x['short_name']):
                doc_lines.append(f"- **{model['full_name']}**")
                if model['architecture']:
                    doc_lines.append(f"  - Architecture: `{model['architecture']}`")
                if model['size']:
                    doc_lines.append(f"  - Size: `{model['size']}`")
                if model['entity_types']:
                    doc_lines.append(f"  - Entity Types: `{', '.join(model['entity_types'])}`")
                if model['recommended_confidence']:
                    doc_lines.append(f"  - Recommended Confidence: `{model['recommended_confidence']}`")
                doc_lines.append("")

        if zeroshot_models:
            doc_lines.append("#### Zero-Shot Models (GLiNER)")
            doc_lines.append("")
            for model in sorted(zeroshot_models, key=lambda x: x['short_name']):
                doc_lines.append(f"- **{model['full_name']}**")
                if model['size']:
                    doc_lines.append(f"  - Size: `{model['size']}`")
                doc_lines.append("")

        if pii_models:
            doc_lines.append("#### PII/Privacy Models")
            doc_lines.append("")
            for model in sorted(pii_models, key=lambda x: x['short_name']):
                doc_lines.append(f"- **{model['full_name']}**")
                if model['architecture']:
                    doc_lines.append(f"  - Architecture: `{model['architecture']}`")
                if model['size']:
                    doc_lines.append(f"  - Size: `{model['size']}`")
                if model['entity_types']:
                    doc_lines.append(f"  - Entity Types: `{', '.join(model['entity_types'])}`")
                doc_lines.append("")

    doc_lines.append("---")
    doc_lines.append("")

    # Architecture listings
    doc_lines.append("## Models by Architecture")
    doc_lines.append("")

    for arch in sorted(models_by_architecture.keys(), key=lambda x: len(models_by_architecture[x]), reverse=True):
        models = models_by_architecture[arch]
        doc_lines.append(f"### {arch} ({len(models)} models)")
        doc_lines.append("")
        for model in sorted(models, key=lambda x: x['short_name']):
            doc_lines.append(f"- {model['full_name']}")
        doc_lines.append("")

    doc_lines.append("---")
    doc_lines.append("")

    # Size listings
    doc_lines.append("## Models by Size")
    doc_lines.append("")

    for size in sorted(models_by_size.keys(),
                       key=lambda x: int(x.replace('M', '')) if x.replace('M', '').isdigit() else 0):
        models = models_by_size[size]
        doc_lines.append(f"### {size} Parameters ({len(models)} models)")
        doc_lines.append("")
        for model in sorted(models, key=lambda x: x['short_name']):
            doc_lines.append(f"- {model['full_name']}")
        doc_lines.append("")

    doc_lines.append("---")
    doc_lines.append("")

    # Quick reference table
    doc_lines.append("## Quick Reference Table")
    doc_lines.append("")
    doc_lines.append("| Category | Type | Architecture | Size | Model Name |")
    doc_lines.append("|----------|------|--------------|------|------------|")

    for category in sorted(models_by_category.keys()):
        for model in sorted(models_by_category[category], key=lambda x: x['short_name']):
            doc_lines.append(
                f"| {category} | {model['type']} | "
                f"{model['architecture'] or 'N/A'} | {model['size'] or 'N/A'} | "
                f"{model['short_name']} |"
            )

    doc_lines.append("")
    doc_lines.append("---")
    doc_lines.append("")
    doc_lines.append("## Usage Examples by Category")
    doc_lines.append("")

    # Add usage examples for each category
    usage_examples = {
        'Disease': '```python\nfrom openmed import analyze_text\n\nresult = analyze_text(\n    "Patient diagnosed with type 2 diabetes and hypertension",\n    model_name="OpenMed/OpenMed-NER-DiseaseDetect-SuperClinical-434M",\n    device="mps"\n)\n```',
        'Pharmaceutical': '```python\nresult = analyze_text(\n    "Prescribed metformin 500mg and lisinopril 10mg",\n    model_name="OpenMed/OpenMed-NER-PharmaDetect-SuperClinical-434M",\n    device="mps"\n)\n```',
        'Privacy': '```python\nfrom openmed import extract_pii\n\nresult = extract_pii(\n    "Patient John Doe, DOB: 01/15/1970, MRN: 123456",\n    model_name="OpenMed/OpenMed-PII-SuperClinical-Large-434M-v1"\n)\n```'
    }

    for category, example in usage_examples.items():
        if category in models_by_category:
            doc_lines.append(f"### {category}")
            doc_lines.append("")
            doc_lines.append(example)
            doc_lines.append("")

    # Save to file
    doc_content = '\n'.join(doc_lines)
    output_path = Path('../docs/openmed_complete_model_mapping.md')
    output_path.write_text(doc_content)

    # Also save as JSON for programmatic access
    json_data = {
        'total_models': total_models,
        'categories': {cat: [m['full_name'] for m in models] for cat, models in models_by_category.items()},
        'architectures': {arch: [m['full_name'] for m in models] for arch, models in models_by_architecture.items()},
        'sizes': {size: [m['full_name'] for m in models] for size, models in models_by_size.items()},
        'detailed_models': {
            cat: [
                {
                    'name': m['full_name'],
                    'type': m['type'],
                    'architecture': m['architecture'],
                    'size': m['size'],
                    'entity_types': m['entity_types'],
                    'confidence': m['recommended_confidence']
                }
                for m in models
            ]
            for cat, models in models_by_category.items()
        }
    }

    json_path = Path('../docs/openmed_model_mapping.json')
    json_path.write_text(json.dumps(json_data, indent=2))

    print(f"\n✅ Documentation generated successfully!")
    print(f"📄 Markdown: {output_path}")
    print(f"📊 JSON: {json_path}")

    return doc_content, json_data


# Run the generator
doc, data = generate_comprehensive_model_mapping()

print("\n" + "=" * 60)
print("QUICK SUMMARY:")
print("=" * 60)
print(f"Total Models: {data['total_models']}")
print(f"\nModels by Category:")
for cat, models in sorted(data['categories'].items(), key=lambda x: len(x[1]), reverse=True):
    print(f"  {cat}: {len(models)} models")