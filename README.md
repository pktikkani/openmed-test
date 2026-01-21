# OpenMed Testing Project

A comprehensive testing suite for the [OpenMed](https://github.com/openmed-ai/openmed) library, which provides state-of-the-art medical Named Entity Recognition (NER) models.

## Overview

This project tests various OpenMed models for medical entity extraction including:
- **Anatomy** detection
- **Chemical** compound identification
- **Disease** recognition
- **Pharmaceutical** entity extraction
- And more...

## Requirements

- Python 3.12+
- [uv](https://github.com/astral-sh/uv) package manager

## Installation

This project uses `uv` for dependency management. To set up:

```bash
# Clone the repository
git clone <repository-url>
cd openmed-test

# Install dependencies with uv
uv sync
```

## Project Structure

```
openmed-test/
├── tests/                       # Entity detection test scripts
│   ├── anatomy_test.py          # Anatomical entity detection
│   ├── chemical_test.py         # Chemical compound detection
│   ├── disease_test.py          # Disease recognition
│   ├── dna_test.py              # DNA sequence detection
│   ├── oncology_test.py         # Oncology entity detection
│   ├── organism_test.py         # Organism detection
│   ├── pathology_test.py        # Pathology entity detection
│   ├── pII_test.py              # PII/Privacy detection
│   ├── protien_test.py          # Protein entity detection
│   └── species_test.py          # Species detection
├── utilities/                   # Utility scripts
│   ├── gen_doc.py               # Model documentation generator
│   └── model_names.py           # List available models and categories
├── docs/                        # Generated documentation
│   ├── openmed_complete_model_mapping.md   # Human-readable model catalog
│   └── openmed_model_mapping.json          # Machine-readable model data
├── pyproject.toml               # Project configuration and dependencies
└── README.md
```

## Usage

### Running Entity Detection Tests

All test scripts are located in the `tests/` directory:

```bash
# Anatomy detection (organs, body parts)
uv run python tests/anatomy_test.py

# Chemical compound detection
uv run python tests/chemical_test.py

# Disease recognition
uv run python tests/disease_test.py

# DNA sequence detection
uv run python tests/dna_test.py

# Oncology entity detection
uv run python tests/oncology_test.py

# Organism detection
uv run python tests/organism_test.py

# Pathology entity detection
uv run python tests/pathology_test.py

# PII/Privacy detection
uv run python tests/pII_test.py

# Protein entity detection
uv run python tests/protien_test.py

# Species detection
uv run python tests/species_test.py
```

### Exploring Available Models

List all available models, categories, and detailed model information:

```bash
uv run python utilities/model_names.py
```

### Generating Model Documentation

Generate comprehensive documentation for all OpenMed models:

```bash
uv run python utilities/gen_doc.py
```

This creates files in the `docs/` directory:
- `openmed_complete_model_mapping.md` - Human-readable documentation with all models organized by category, architecture, and size
- `openmed_model_mapping.json` - Machine-readable JSON data for programmatic access

## Example Code

```python
from openmed import analyze_text

# Analyze text for anatomical entities
result = analyze_text(
    text="Patient has pain in the left ventricle and right atrium.",
    model_name="OpenMed/OpenMed-NER-AnatomyDetect-ElectraMed-560M",
    confidence_threshold=0.6,
    device="mps"  # Use "cuda" for NVIDIA GPUs or "cpu" for CPU
)

# Print detected entities
for entity in result.entities:
    print(f"{entity.label}: '{entity.text}' (confidence: {entity.confidence:.2f})")
```

## Device Support

The test scripts are configured for Apple Silicon (`device="mps"`). Modify the `device` parameter based on your hardware:
- `"mps"` - Apple Silicon (M1/M2/M3)
- `"cuda"` - NVIDIA GPUs
- `"cpu"` - CPU fallback

## Model Categories

OpenMed provides 100+ models across various medical domains:
- Anatomy
- Chemical
- Disease
- DNA
- Oncology
- Organism
- Pathology
- Protein
- Species
- PII/Privacy detection

See `docs/openmed_complete_model_mapping.md` for the full model catalog.

## License

See the [OpenMed repository](https://github.com/openmed-ai/openmed) for license information.