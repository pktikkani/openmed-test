from openmed import analyze_text

# Test text with protein entities
text = """
Western blot detected elevated KRAS protein expression in tumor cells.
Immunohistochemistry showed positive staining for p53 and EGFR proteins.
Mass spectrometry identified insulin, hemoglobin, and albumin in blood sample.
BRCA1 protein levels were significantly reduced.
Analysis revealed mutations affecting TP53, ALK, and BRAF protein function.
Cytokine panel measured IL-6, TNF-alpha, and interferon-gamma concentrations.
"""

# Run analysis
result = analyze_text(
    text=text,
    model_name="OpenMed/OpenMed-NER-ProteinDetect-SuperClinical-434M",
    confidence_threshold=0.65,
    device="mps"
)

# Print results
print(f"Found {len(result.entities)} entities:\n")
for entity in result.entities:
    print(f"{entity.label}: '{entity.text}' (confidence: {entity.confidence:.2f})")