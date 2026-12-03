import streamlit as st
from app.retrieval.europe_pmc import search_literature

st.set_page_config(
    page_title="Literature Explorer | MediGenesis AI",
    page_icon="🧬",
    layout="wide",
)

st.title("🧬 Biomedical Literature Explorer")
st.write("Search real biomedical publications to support drug discovery research.")

query = st.text_input(
    "Disease, drug, gene, or research topic",
    placeholder="e.g., Alzheimer's disease drug discovery",
)

limit = st.slider("Maximum publications", min_value=5, max_value=30, value=10)

if st.button("Search Literature", type="primary"):
    if not query.strip():
        st.warning("Enter a biomedical research topic first.")
    else:
        with st.spinner("Searching Europe PMC..."):
            try:
                papers = search_literature(query, limit)

                if not papers:
                    st.info("No publications found. Try another search query.")
                else:
                    st.success(f"Found {len(papers)} publications.")

                    for index, paper in enumerate(papers, start=1):
                        with st.expander(
                            f"{index}. {paper['title']}"
                        ):
                            st.write(
                                f"**Authors:** {paper['authors']}"
                            )
                            st.write(
                                f"**Journal:** {paper['journal']}"
                            )
                            st.write(
                                f"**Year:** {paper['year'] or 'Not available'}"
                            )
                            st.write("**Abstract:**")
                            st.write(paper["abstract"])

                            if paper["doi"]:
                                st.write(f"**DOI:** {paper['doi']}")

                            st.link_button(
                                "Read Original Publication",
                                paper["url"],
                            )

            except RuntimeError as exc:
                st.error(str(exc))