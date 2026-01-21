from openmed import analyze_text

text = """
Zoonotic transmission from bats and pangolins to humans documented.
Veterinary exam found Toxoplasma gondii and Giardia lamblia parasites.
Research studied immune response in mice, rats, and rabbits.
Patient bitten by dog infected with rabies virus from wild raccoons.
Microbiome analysis revealed Lactobacillus, Bifidobacterium, and E. coli species.
Mosquitoes carrying Plasmodium falciparum and Anopheles gambiae vectors identified.
"""

result = analyze_text(
    text=text,
    model_name="OpenMed/OpenMed-NER-SpeciesDetect-SuperClinical-434M",
    confidence_threshold=0.6,
    device="mps"
)

# Filter out unwanted entities
filtered_entities = [
    e for e in result.entities
    if e.text.lower() not in ['patient', 'patients', 'human', 'humans']
]

print(f"Found {len(filtered_entities)} entities (filtered):\n")
for entity in filtered_entities:
    print(f"{entity.label}: '{entity.text}' (confidence: {entity.confidence:.2f})")