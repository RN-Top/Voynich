import json

import streamlit as st

st.set_page_config(page_title="Voynich Investigation", layout="wide")


@st.cache_data
def load(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return None


integrated = load("voynich_integrated.json")
control = load("voynich_control.json")
meta = (integrated or {}).get("metadata", {})

st.title("Voynich Manuscript Investigation")
st.subheader("An open, testable dataset of the Voynich text and pictures, and the tests run on it")
st.caption(
    "Erin Rae Toppe · independent review: Juan Gabriel Molina · "
    "no decipherment is claimed"
)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Pages and panels", meta.get("folios_total", "—"))
words = meta.get("total_words")
c2.metric("Words", f"{words:,}" if isinstance(words, int) else "—")
c3.metric("Linked to Yale photos", meta.get("yale_image_coverage", "—"))
c4.metric("Status", "Ongoing")

st.markdown("---")

tab1, tab2, tab3, tab4, tab5 = st.tabs(
    ["What holds up", "Ruled out", "Open questions", "Data", "How we work"]
)

with tab1:
    st.markdown("## Results that have passed testing")
    st.write(
        "Each was pre-registered: the prediction and the pass rule were written "
        "down before the test ran. FOR_REVIEWERS.md has the rerun commands."
    )
    st.markdown("### Plant pages are linked to star labels")
    st.write(
        "Opening words on the herbal pages share rare spellings with the star "
        "labels on f67r2 and f68r1–3: **14 of 128, against 4.5 expected "
        "(p = 0.0001)**. It held up when rerun on the integrated file. "
        "Examples: *koaiin* (f3v) ~ *okoaly* (f68r1), *pocheody* (f16r) ~ "
        "*opocphor* (f68r2). This is the strongest link so far between the "
        "text and the pictures."
    )
    st.write(
        "Published as a preprint: [Voynich herbal pages share rare spellings "
        "with star labels](https://doi.org/10.5281/zenodo.25142669) "
        "(Zenodo, 2026)."
    )
    st.markdown("### The text has real structure")
    st.write(
        "- Word order carries information; shuffling it weakens the patterns.\n"
        "- A word's ending predicts how the next word begins.\n"
        "- Words ending in -m / -am sit at line ends far more than chance.\n"
        "- Pages on the same sheet of parchment share more vocabulary."
    )
    st.markdown("### It is not a simple letter-swap cipher")
    st.write(
        "36 substitution variants in the style of Giovanni Fontana's cipher "
        "methods failed to decode the text, although the same solver cracks "
        "real Latin and Italian enciphered the same way at 94–100%."
    )

with tab2:
    st.markdown("## Tested and ruled out")
    st.write("Failed tests stay on record next to the ones that passed.")
    st.markdown("### 82.9% \"pharmaceutical\" decryption: withdrawn")
    st.write(
        "The count reproduces, but a randomly scrambled key scores the same "
        "(mean 83.1% over 200 runs). 161 of the key's 174 letter pairs map to "
        "four outputs that are all on the inventory, so almost any text passes."
    )
    st.markdown("### Other ideas tested")
    st.write(
        "- Alchemical recipe reading: withdrawn (its \"@ codes\" are "
        "transcription markup).\n"
        "- Plant pages match their sign's zodiac page: 0 of 19, expected 0.11.\n"
        "- Words on the flower-like round diagrams match plant names: 9 vs "
        "18.7 expected.\n"
        "- The Pleiades label's rare piece *doa* ties three plant pages to the "
        "Pleiades page: 4 vs 6.2 expected.\n"
        "- Herb → star → remedy chains; Venetian and German glosses; zodiac "
        "labels as day names; 28 lunar mansions; Irish lexicon: not supported."
    )

with tab3:
    st.markdown("## Open questions")
    with st.expander("Which plants are on the star-linked pages?", expanded=True):
        st.write(
            "The plant–star link can't be read as words yet, because proposed "
            "plant identifications disagree. Next step: compare the 14 "
            "star-linked drawings with labelled herbals from the same region "
            "and time (the Carrara Herbal from Padua, BL Egerton 2020; the "
            "Belluno herbal, BL Add MS 41623)."
        )
    with st.expander("Giovanni Fontana as author"):
        st.write(
            "Padua physician and cipher writer (degrees 1418 and 1421), inside "
            "the parchment's radiocarbon range (1404–1438). Simple versions of "
            "his cipher methods are ruled out, but that doesn't rule him out as "
            "author. A handwriting comparison and records from Padua would "
            "test it."
        )

with tab4:
    st.markdown("## The integrated file")
    st.write(
        "**voynich_integrated.json** holds the whole manuscript in book order: "
        "each page's ZL3b text, labels, drawing type and Yale photo link(s)."
    )
    st.write(
        "**voynich_control.json** is the same file with words shuffled across "
        "pages. Any pattern found in the real file should be checked here too."
    )
    if meta:
        keys = ["text_source", "image_source", "folios_total", "total_words",
                "unique_words", "total_lines", "yale_image_coverage"]
        st.json({k: meta.get(k) for k in keys if k in meta})
    col1, col2 = st.columns(2)
    if integrated:
        col1.download_button("Download voynich_integrated.json",
                             json.dumps(integrated), "voynich_integrated.json",
                             "application/json")
    if control:
        col2.download_button("Download voynich_control.json",
                             json.dumps(control), "voynich_control.json",
                             "application/json")

with tab5:
    st.markdown("## How we work")
    st.write(
        "- **Fix the test before running it.** The prediction, comparison and "
        "pass rule are committed first.\n"
        "- **Keep every result.** Failed tests stay on record.\n"
        "- **Check against a control.** Every pattern is compared with shuffled "
        "or random text.\n"
        "- **A reading must predict.** A meaning counts only if it works on "
        "pages it wasn't built from."
    )
    st.markdown("### Sources")
    st.write(
        "- Transliteration: ZL3b by René Zandbergen and Gabriel Landini "
        "(voynich.nu)\n"
        "- Images: Yale Beinecke Library, MS 408\n"
        "- Preprint: https://doi.org/10.5281/zenodo.25142669\n"
        "- Code, tests and results: https://github.com/RN-Top/Voynich"
    )

st.markdown("---")
st.caption("Last updated 12 December 2026 · open investigation, not a claimed solution")
