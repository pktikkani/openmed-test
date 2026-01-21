from openmed import analyze_text

# Test text with pathology entities
text = """
Biopsy shows chronic inflammation with fibrosis and necrosis.
Histopathology revealed epithelial dysplasia and cellular atypia.
Specimen demonstrates acute hemorrhage and edema.
Microscopic examination found granulomatous inflammation and calcification.
Tissue section shows hypertrophy, hyperplasia, and ischemic changes.
Pathology report notes metaplasia and focal ulceration.
"""

# Run analysis
result = analyze_text(
    text=text,
    model_name="OpenMed/OpenMed-NER-PathologyDetect-SuperClinical-434M",
    confidence_threshold=0.65,
    device="mps"
)

# Print results
print(f"Found {len(result.entities)} entities:\n")
for entity in result.entities:
    print(f"{entity.label}: '{entity.text}' (confidence: {entity.confidence:.2f})")