from openmed import extract_pii, OpenMedConfig

# Test text with PII entities
text = """
Patient: John Michael Smith
DOB: 03/15/1985
SSN: 123-45-6789
MRN: MR-987654321
Address: 456 Oak Street, Boston, MA 02101
Phone: (617) 555-0123
Email: john.smith@email.com
Insurance: Blue Cross Policy #BC-445566
Next appointment: 01/25/2026
"""

# Create config with device setting
config = OpenMedConfig(device="mps")

# Run PII extraction
result = extract_pii(
    text=text,
    model_name="OpenMed/OpenMed-PII-SuperClinical-Large-434M-v1",
    use_smart_merging=True,
    confidence_threshold=0.5,
    config=config
)

# Print results
print(f"Found {len(result.entities)} PII entities:\n")
for entity in result.entities:
    print(f"{entity.label}: '{entity.text}' (confidence: {entity.confidence:.2f})")