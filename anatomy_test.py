from openmed import analyze_text

# Test text with anatomical entities
text = """
Patient has pain in the left ventricle and right atrium. 
Liver and spleen show abnormalities. Lungs are clear.
Brain scan shows normal cerebral cortex and hippocampus.
"""

# Run analysis
result = analyze_text(
    text=text,
    model_name="OpenMed/OpenMed-NER-AnatomyDetect-ElectraMed-560M",
    confidence_threshold=0.6,
    device="mps"
)

# Print results
print(f"Found {len(result.entities)} entities:\n")
for entity in result.entities:
    print(f"{entity.label}: '{entity.text}' (confidence: {entity.confidence:.2f})")