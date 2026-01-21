from openmed import analyze_text

# Test text with chemical entities
text = """
Patient's blood work shows elevated glucose and sodium chloride levels.
Treatment includes administration of acetaminophen and calcium carbonate.
Laboratory found traces of potassium permanganate and hydrogen peroxide.
Urine analysis detected creatinine and urea nitrogen abnormalities.
"""

# Run analysis
result = analyze_text(
    text=text,
    model_name="OpenMed/OpenMed-NER-ChemicalDetect-SuperClinical-434M",
    confidence_threshold=0.65,
    device="mps"
)

# Print results
print(f"Found {len(result.entities)} entities:\n")
for entity in result.entities:
    print(f"{entity.label}: '{entity.text}' (confidence: {entity.confidence:.2f})")