from openmed import analyze_text

# Test text with organism entities
text = """
Culture results show infection with Staphylococcus aureus and Escherichia coli.
Patient tested positive for Mycobacterium tuberculosis.
Wound swab detected Pseudomonas aeruginosa and Candida albicans.
Blood culture grew Streptococcus pneumoniae.
Stool sample revealed presence of Clostridium difficile and Salmonella enterica.
PCR confirmed Human papillomavirus infection.
"""

# Run analysis
result = analyze_text(
    text=text,
    model_name="OpenMed/OpenMed-NER-OrganismDetect-SuperClinical-434M",
    confidence_threshold=0.6,
    device="mps"
)

# Print results
print(f"Found {len(result.entities)} entities:\n")
for entity in result.entities:
    print(f"{entity.label}: '{entity.text}' (confidence: {entity.confidence:.2f})")