from openmed import analyze_text

# Test text with DNA/genetic entities
text = """
Genetic testing revealed mutations in the BRCA1 and BRCA2 genes.
DNA sequencing showed variants in TP53, KRAS, and EGFR regions.
The patient carries a deletion in chromosome 17p13.
PCR amplification of the CFTR gene showed no abnormalities.
Analysis detected methylation patterns in the promoter region.
"""

# Run analysis
result = analyze_text(
    text=text,
    model_name="OpenMed/OpenMed-NER-DNADetect-SuperClinical-434M",
    confidence_threshold=0.5,
    device="mps"
)

# Print results
print(f"Found {len(result.entities)} entities:\n")
for entity in result.entities:
    print(f"{entity.label}: '{entity.text}' (confidence: {entity.confidence:.2f})")