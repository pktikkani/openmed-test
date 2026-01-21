from openmed import analyze_text

# Test text with oncology/cancer entities
text = """
Patient diagnosed with stage III colorectal carcinoma with metastasis to liver.
Biopsy confirmed adenocarcinoma in the pancreatic tissue.
CT scan revealed small cell lung cancer in the right lobe.
Previous history of breast cancer treated with chemotherapy.
Molecular testing shows HER2-positive invasive ductal carcinoma.
Screening detected early melanoma and basal cell carcinoma on skin.
"""

# Run analysis
result = analyze_text(
    text=text,
    model_name="OpenMed/OpenMed-NER-OncologyDetect-SuperClinical-434M",
    confidence_threshold=0.65,
    device="mps"
)

# Print results
print(f"Found {len(result.entities)} entities:\n")
for entity in result.entities:
    print(f"{entity.label}: '{entity.text}' (confidence: {entity.confidence:.2f})")