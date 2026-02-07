import streamlit as st

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="Molecular Causality Engine",
    layout="wide"
)

# ================= CSS =================
st.markdown("""
<style>
header, footer, #MainMenu {visibility: hidden;}
.block-container {padding-top: 1rem;}

.stApp {
    background: linear-gradient(180deg, #170021, #2a003d);
    font-family: "Segoe UI", sans-serif;
}

h1 {color: #efe6ff; font-size: 42px;}
h2, h3 {color: #dbc9ff;}

.card {
    background-color: #2c2c38;
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #4b2a6f;
    box-shadow: 0 6px 20px rgba(0,0,0,0.4);
    margin-bottom: 20px;
}

p, li, label {
    color: #e6d9ff;
    font-size: 16px;
}

input {
    background-color: #1a1a24 !important;
    color: #e6d9ff !important;
    border-radius: 8px !important;
    border: 1px solid #4b2a6f !important;
}

.stButton button {
    background: linear-gradient(135deg, #7c3aed, #9333ea);
    color: white;
    font-weight: bold;
    border-radius: 10px;
    padding: 10px 24px;
    border: none;
}

.aa-box {
    display:inline-block;
    width:20px;
    height:20px;
    text-align:center;
    margin:1px;
    border-radius:4px;
    font-size:14px;
    font-weight:bold;
}

.nuc-box {
    display:inline-block;
    width:16px;
    height:16px;
    text-align:center;
    margin:0.5px;
    border-radius:2px;
    font-size:12px;
    font-weight:bold;
}
</style>
""", unsafe_allow_html=True)

# ================= TITLE =================
st.markdown("""
<h1>🧬 Molecular Causality Engine</h1>
<p style="font-size:18px;">
Amino-acid mutation → biochemical disruption → pathway → symptoms → protein & DNA map
</p>
""", unsafe_allow_html=True)

# ================= INPUT =================
st.markdown("<div class='card'>", unsafe_allow_html=True)
wt = st.text_input("Wild-type amino acid (single letter)", max_chars=1)
mt = st.text_input("Mutant amino acid (single letter)", max_chars=1)
pos = st.number_input("Protein position", min_value=1, step=1)
seq_len = st.number_input("Protein length for visualization", min_value=10, step=10, value=50)
dna_len = seq_len * 3
analyze = st.button("Analyze Mutation")
st.markdown("</div>", unsafe_allow_html=True)

# ================= AMINO ACIDS & PROPERTIES =================
aa_data = {
    "A": ("Alanine", "Non-polar", "GCU/GCC/GCA/GCG"),
    "V": ("Valine", "Non-polar", "GUU/GUC/GUA/GUG"),
    "L": ("Leucine", "Non-polar", "UUA/UUG/CUU/CUC/CUA/CUG"),
    "I": ("Isoleucine", "Non-polar", "AUU/AUC/AUA"),
    "M": ("Methionine", "Non-polar", "AUG"),
    "F": ("Phenylalanine", "Aromatic", "UUU/UUC"),
    "Y": ("Tyrosine", "Aromatic", "UAU/UAC"),
    "W": ("Tryptophan", "Aromatic", "UGG"),
    "S": ("Serine", "Polar", "UCU/UCC/UCA/UCG/AGU/AGC"),
    "T": ("Threonine", "Polar", "ACU/ACC/ACA/ACG"),
    "N": ("Asparagine", "Polar", "AAU/AAC"),
    "Q": ("Glutamine", "Polar", "CAA/CAG"),
    "C": ("Cysteine", "Sulfur-containing", "UGU/UGC"),
    "G": ("Glycine", "Flexible", "GGU/GGC/GGA/GGG"),
    "P": ("Proline", "Rigid", "CCU/CCC/CCA/CCG"),
    "D": ("Aspartate", "Acidic", "GAU/GAC"),
    "E": ("Glutamate", "Acidic", "GAA/GAG"),
    "K": ("Lysine", "Basic", "AAA/AAG"),
    "R": ("Arginine", "Basic", "CGU/CGC/CGA/CGG/AGA/AGG"),
    "H": ("Histidine", "Basic", "CAU/CAC")
}

property_colors = {
    "Non-polar": "#a6a6a6",
    "Polar": "#5bc0de",
    "Acidic": "#ff6666",
    "Basic": "#ffcc66",
    "Aromatic": "#9966ff",
    "Sulfur-containing": "#ffff66",
    "Flexible": "#66ff66",
    "Rigid": "#ff66ff"
}

# ================= PATHWAYS & SYMPTOMS =================
pathways = {
    "Structural": ["Protein folding", "Stability control"],
    "Binding": ["Ligand binding", "Receptor interaction"],
    "Signaling": ["MAPK", "PI3K-AKT"],
    "Phosphorylation": ["Kinase signaling", "Cell cycle"],
    "Catalysis": ["Metabolic enzymes", "TCA cycle"],
    "DNA binding": ["Transcription regulation"],
    "Disulfide": ["Protein stabilization"],
    "Conformational": ["Flexibility adaptation"],
    "Helix breaker": ["Secondary structure disruption"],
    "Translation": ["Protein synthesis"]
}

symptoms = {
    "Structural": ["Protein misfolding", "Loss of function"],
    "Binding": ["Signal loss", "Drug resistance"],
    "Signaling": ["Cancer risk", "Growth defects"],
    "Phosphorylation": ["Cell cycle arrest"],
    "Catalysis": ["Metabolic disorders", "Energy deficiency"],
    "DNA binding": ["Gene dysregulation"],
    "Disulfide": ["Misfolded proteins", "Stability loss"],
    "Conformational": ["Protein flexibility loss"],
    "Helix breaker": ["Secondary structure defect"],
    "Translation": ["Defective protein production"]
}

# ================= PROPERTY SHIFT IMPACT =================
property_shift_map = {
    ("Non-polar", "Polar"): ("Structural", "Severe"),
    ("Non-polar", "Acidic"): ("Structural", "Severe"),
    ("Non-polar", "Basic"): ("Structural", "Severe"),
    ("Non-polar", "Aromatic"): ("Binding", "Moderate"),
    ("Polar", "Non-polar"): ("Structural", "Severe"),
    ("Polar", "Acidic"): ("Catalysis", "Moderate"),
    ("Polar", "Basic"): ("DNA binding", "Moderate"),
    ("Aromatic", "Non-polar"): ("Binding", "Moderate"),
    ("Aromatic", "Polar"): ("Signaling", "Moderate"),
    ("Acidic", "Basic"): ("Catalysis", "Severe"),
    ("Basic", "Acidic"): ("DNA binding", "Severe"),
    ("Sulfur-containing", "Non-polar"): ("Disulfide", "Severe"),
    ("Flexible", "Rigid"): ("Conformational", "Moderate"),
    ("Rigid", "Flexible"): ("Helix breaker", "Moderate")
}

# ================= ANALYSIS =================
if analyze and wt and mt:
    wt = wt.upper()
    mt = mt.upper()

    if wt not in aa_data or mt not in aa_data:
        st.error("Please enter valid amino-acid single letter codes (A–Y).")
    else:
        wt_name, wt_prop, wt_codon = aa_data[wt]
        mt_name, mt_prop, mt_codon = aa_data[mt]

        # Severity & affected pathway
        if wt_prop != mt_prop:
            affected, severity_level = property_shift_map.get((wt_prop, mt_prop), ("Structural", "Moderate"))
            severity = f"{severity_level} biochemical disruption"
        else:
            affected = wt_name
            severity = "Mild functional alteration"

        # ================= OUTPUT =================
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("### 🔬 Mutation Summary")
        st.write(f"""
        **Wild-type:** {wt} – {wt_name} ({wt_prop})  
        **Mutant:** {mt} – {mt_name} ({mt_prop})  
        **Position:** {pos}  
        **Severity:** {severity}
        """)
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("### >Biochemical Impact")
        st.write(f"""
        - Change in **{wt_prop} → {mt_prop}**
        - Functional role affected: **{wt_name}**
        """)
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("### >Affected Pathways")
        for p in pathways.get(affected, []):
            st.write(f"- {p}")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("### >Possible Symptoms")
        for s in symptoms.get(affected, []):
            st.write(f"- {s}")
        st.markdown("</div>", unsafe_allow_html=True)

        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("### >Causal Interpretation")
        st.write("""
        A single amino-acid substitution propagates from molecular-scale
        physicochemical changes to pathway-level disruption and finally
        to observable phenotypes.
        """)
        st.markdown("</div>", unsafe_allow_html=True)

        # ================= PROTEIN MAP =================
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("### >Protein Map (Color-coded by property)")
        st.write("Mutation highlighted with red border:")

        seq_html = ""
        for i in range(1, seq_len+1):
            aa = wt if i != pos else mt
            prop = aa_data.get(aa, ("Unknown", "Non-polar"))[1]
            color = property_colors.get(prop, "#888888")
            border = "2px solid red" if i == pos else "1px solid #4b2a6f"
            seq_html += f"<div class='aa-box' style='background:{color}; border:{border};'>{aa}</div>"
        st.markdown(seq_html, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)

        # ================= DNA / mRNA MAP =================
        st.markdown("<div class='card'>", unsafe_allow_html=True)
        st.markdown("### >DNA / mRNA Map (Codon level)")

        dna_seq_html = ""
        for i in range(1, seq_len+1):
            aa = wt if i != pos else mt
            codon = aa_data.get(aa, ("Unknown", "Non-polar", "NNN"))[2].split('/')[0]  # pick first codon for simplicity
            border = "2px solid red" if i == pos else "1px solid #4b2a6f"
            dna_seq_html += f"<div class='nuc-box' style='background:#333333; color:#e6d9ff; border:{border};'>{codon}</div>"
        st.markdown(dna_seq_html, unsafe_allow_html=True)
        st.markdown("</div>", unsafe_allow_html=True)
