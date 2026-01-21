from openmed import analyze_text

# Test text with disease entities
text = """
Patient diagnosed with type 2 diabetes mellitus and hypertension.
Family history includes coronary artery disease and stroke.
Recent tests show signs of chronic kidney disease and osteoarthritis.
Patient also suffers from asthma and gastroesophageal reflux disease.
Screening negative for tuberculosis and hepatitis C.
"""

# Run analysis
result = analyze_text(
    text=text,
    model_name="OpenMed/OpenMed-NER-DiseaseDetect-SuperClinical-434M",
    confidence_threshold=0.65,
    device="mps"
)

# Print results
print(f"Found {len(result.entities)} entities:\n")
for entity in result.entities:
    print(f"{entity.label}: '{entity.text}' (confidence: {entity.confidence:.2f})")