
import streamlit as st
import json
import pandas as pd

from app.core.orchestrator import ResearchOrchestrator


# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------

st.set_page_config(
    page_title="MediGenesis AI",
    page_icon="🧬",
    layout="wide",
    initial_sidebar_state="expanded"
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background-color: #0B1120;
    color: #E5E7EB;
}

[data-testid="stSidebar"] {
    background-color: #101A2C;
    border-right: 1px solid #24334A;
}

[data-testid="stSidebar"] h1 {
    color: #5EEAD4;
}

.main-title {
    font-size: 34px;
    font-weight: 800;
    color: #F8FAFC;
}

.subtitle {
    color: #94A3B8;
    font-size: 14px;
}

.section-title {
    font-size: 21px;
    font-weight: 700;
    color: #F1F5F9;
    margin-top: 20px;
}

.metric-card {
    background: #142238;
    border: 1px solid #263B55;
    padding: 20px;
    border-radius: 12px;
    min-height: 115px;
}

.metric-label {
    color: #94A3B8;
    font-size: 13px;
}

.metric-value {
    color: #5EEAD4;
    font-size: 29px;
    font-weight: 800;
    margin-top: 8px;
}

.info-card {
    background: #142238;
    border: 1px solid #263B55;
    padding: 18px;
    border-radius: 12px;
    margin-bottom: 12px;
}

div.stButton > button {
    background: #0D9488;
    color: white;
    border: none;
    border-radius: 8px;
    font-weight: 600;
    min-height: 43px;
}

div.stButton > button:hover {
    background: #0F766E;
    color: white;
}

.stTextInput input, .stTextArea textarea {
    background-color: #142238;
    color: white;
}

[data-testid='stSidebarNav'] {display: none;}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "research_result" not in st.session_state:
    st.session_state.research_result = None

if "research_query" not in st.session_state:
    st.session_state.research_query = ""


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

if "active_page" not in st.session_state:
    st.session_state.active_page = "Research Dashboard"

def go_to_research():
    st.session_state.active_page = "Start Drug Discovery"

with st.sidebar:

    st.markdown("# 🧬 MediGenesis")
    st.caption("AI-Powered Drug Discovery Platform")

    st.divider()

    page = st.radio(
        "NAVIGATION",
        [
            "Research Dashboard",
            "Start Drug Discovery",
            "Literature Explorer",
            "Knowledge Graph",
            "AI Drug Reasoning",
            "Drug Repurposing",
            "Research Reports"
        ],
        key="active_page",
        label_visibility="visible"
    )

    st.divider()

    st.markdown("### Research Engine")
    st.caption("Evidence-grounded multi-agent framework")

    st.markdown(
        "<span style='color:#5EEAD4'>●</span> "
        "Research system available",
        unsafe_allow_html=True
    )

    st.divider()

    st.caption("MediGenesis AI | Research Prototype")


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------

def metric_card(label, value):
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def get_result():
    result = st.session_state.get("research_result")
    return result if isinstance(result, dict) else None


def safe_list(value):
    return value if isinstance(value, list) else []


# --------------------------------------------------
# RESEARCH DASHBOARD
# --------------------------------------------------

if page == "Research Dashboard":

    st.markdown(
        '<div class="main-title">Research Dashboard</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Your central workspace for biomedical research and drug discovery.</div>',
        unsafe_allow_html=True
    )

    st.write("")

    result = get_result()

    if result:

        literature = result.get("literature") or {}
        evidence = safe_list(result.get("evidence"))
        graph = result.get("knowledge_graph") or {}
        reasoning = result.get("reasoning") or {}

        papers = safe_list(
            literature.get("papers")
            if isinstance(literature, dict)
            else []
        )

        nodes = safe_list(graph.get("nodes"))
        edges = safe_list(graph.get("edges"))
        findings = safe_list(reasoning.get("findings"))

        st.markdown("### Latest Research Overview")

        st.caption(
            f"Research question: {result.get('query', 'Not available')}"
        )

        c1, c2, c3, c4 = st.columns(4)

        with c1:
            metric_card("Publications", len(papers))

        with c2:
            metric_card("Evidence Records", len(evidence))

        with c3:
            metric_card("Graph Nodes", graph.get("node_count", len(nodes)))

        with c4:
            metric_card("Research Findings", len(findings))

    else:

        st.markdown("""
        <div class="info-card">
            <h3>Welcome to MediGenesis AI</h3>
            <p style="color:#94A3B8">
            Explore biomedical literature, identify potential therapeutic
            targets and generate evidence-linked research insights.
            </p>
            <p style="color:#5EEAD4">
            Start your first research workflow to see results here.
            </p>
        </div>
        """, unsafe_allow_html=True)

        st.button(
            "Start New Research",
            use_container_width=True,
            on_click=go_to_research
        )

    st.markdown("### Platform Capabilities")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class="info-card">
            <h4>📚 Literature Intelligence</h4>
            <p class="subtitle">Retrieve biomedical publications and extract supporting evidence.</p>
        </div>
        <div class="info-card">
            <h4>🧬 Knowledge Graph</h4>
            <p class="subtitle">Explore relationships between research topics and biological concepts.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="info-card">
            <h4>🎯 Target Prioritization</h4>
            <p class="subtitle">Rank potential biological targets using retrieved literature support.</p>
        </div>
        <div class="info-card">
            <h4>📊 Research Intelligence</h4>
            <p class="subtitle">Generate structured findings with source traceability.</p>
        </div>
        """, unsafe_allow_html=True)


# --------------------------------------------------
# START DRUG DISCOVERY
# --------------------------------------------------

elif page == "Start Drug Discovery":

    st.markdown(
        '<div class="main-title">Start Drug Discovery</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Define a biomedical research question and initiate the AI research workflow.</div>',
        unsafe_allow_html=True
    )

    st.write("")

    with st.form("research_form"):

        st.markdown("### Research Configuration")

        query = st.text_input(
            "Disease or research question",
            placeholder="Example: Alzheimer's disease"
        )

        objective = st.selectbox(
            "Research objective",
            [
                "Explore new drug targets",
                "Drug repurposing",
                "Both new discovery and repurposing",
                "Biomedical literature analysis"
            ]
        )

        limit = st.slider(
            "Maximum publications to retrieve",
            min_value=5,
            max_value=30,
            value=10
        )

        submitted = st.form_submit_button(
            "Run Research Analysis",
            use_container_width=True
        )

    if submitted:

        if not query.strip():

            st.warning("Please enter a disease or research question.")

        else:

            try:

                with st.spinner(
                    "MediGenesis AI is processing your research..."
                ):

                    orchestrator = ResearchOrchestrator()

                    result = orchestrator.run(
                        query.strip(),
                        limit
                    )

                    st.session_state.research_result = result
                    st.session_state.research_query = query.strip()
                    st.session_state.research_objective = objective

                st.success("Research workflow completed successfully!")

                st.rerun()

            except Exception as error:

                st.error("Research workflow failed.")
                st.exception(error)


# --------------------------------------------------
# LITERATURE EXPLORER
# --------------------------------------------------

elif page == "Literature Explorer":

    st.markdown(
        '<div class="main-title">Literature Explorer</div>',
        unsafe_allow_html=True
    )

    result = get_result()

    if not result:

        st.info("Run a research workflow first.")

    else:

        literature = result.get("literature") or {}
        papers = safe_list(
            literature.get("papers")
            if isinstance(literature, dict)
            else []
        )

        st.write(f"Publications retrieved: **{len(papers)}**")

        for index, paper in enumerate(papers, 1):

            with st.expander(
                f"{index}. {paper.get('title', 'Untitled publication')}"
            ):

                st.write("**Year:**", paper.get("year", "Not available"))
                st.write("**Journal:**", paper.get("journal", "Not available"))
                st.write("**DOI:**", paper.get("doi", "Not available"))

                if paper.get("abstract"):
                    st.write("**Abstract**")
                    st.write(paper["abstract"])

                if paper.get("source_url"):
                    st.markdown(
                        f"[Open Publication]({paper['source_url']})"
                    )


# --------------------------------------------------

# --------------------------------------------------
# KNOWLEDGE GRAPH
# --------------------------------------------------

elif page == "Knowledge Graph":

    st.markdown(
        '<div class="main-title">Biomedical Knowledge Graph</div>',
        unsafe_allow_html=True
    )

    result = get_result()

    if not result:
        st.info("Run a research workflow first.")

    else:
        import json

        graph = result.get("knowledge_graph") or {}
        nodes = safe_list(graph.get("nodes"))
        edges = safe_list(graph.get("edges"))

        c1, c2 = st.columns(2)

        with c1:
            metric_card("Total Nodes", graph.get("node_count", len(nodes)))

        with c2:
            metric_card("Total Relationships", graph.get("edge_count", len(edges)))

        if nodes:

            def node_name(item):
                if isinstance(item, dict):
                    return str(
                        item.get("id")
                        or item.get("name")
                        or item.get("label")
                        or "Unknown"
                    )
                return str(item)

            node_ids = {node_name(n) for n in nodes}

            # Biomedical node styling
            node_colors = {
                "DISEASE": "#1D4ED8",
                "PROTEIN": "#047857",
                "GENE": "#7C3AED",
                "BIOLOGICAL_PROCESS": "#C2410C",
                "MOLECULE": "#0E7490",
                "TECHNOLOGY": "#A16207",
                "PUBLICATION": "#475569",
                "RESEARCH_TOPIC": "#BE185D"
            }

            node_metadata = {}
            for item in nodes:
                if isinstance(item, dict):
                    name = node_name(item)
                    node_type = str(
                        item.get("node_type")
                        or item.get("entity_type")
                        or item.get("type")
                        or "OTHER"
                    ).upper()
                    node_metadata[name] = node_type

            dot = [
                'graph MediGenesis {',
                'graph [bgcolor="#0B1120", overlap=false, splines=true, '
                'fontname="Arial", label="Biomedical Research Knowledge Graph", '
                'fontcolor="white", labelloc="t", fontsize=18, pad=0.3];',
                'node [shape=box, style="rounded,filled", '
                'fontcolor="white", fontname="Arial", fontsize=10, '
                'margin="0.16,0.10"];',
                'edge [color="#94A3B8", fontcolor="#E2E8F0", '
                'fontsize=8, fontname="Arial"];'
            ]

            for node in node_ids:
                node_type = node_metadata.get(node, "OTHER")
                fill = node_colors.get(node_type, "#334155")

                dot.append(
                    f'{json.dumps(node)} '
                    f'[label={json.dumps(node)}, '
                    f'fillcolor="{fill}", color="#CBD5E1", penwidth=1.3];'
                )

            valid_edges = 0

            for edge in edges:

                if isinstance(edge, dict):
                    source = edge.get("source")
                    target = edge.get("target")
                    relation = edge.get("relationship", "RELATED_TO")

                elif isinstance(edge, (list, tuple)) and len(edge) >= 2:
                    source = edge[0]
                    target = edge[1]
                    relation = (
                        edge[2].get("relationship", "RELATED_TO")
                        if len(edge) > 2 and isinstance(edge[2], dict)
                        else "RELATED_TO"
                    )
                else:
                    continue

                source = node_name(source)
                target = node_name(target)

                if source in node_ids and target in node_ids:
                    dot.append(
                        f'{json.dumps(source)} -- {json.dumps(target)} '
                        f'[label={json.dumps(str(relation))}, '
                        f'color="#64748B", penwidth=1.2];'
                    )
                    valid_edges += 1

            dot.append("}")

            st.markdown("### Biomedical Entity Legend")
            legend_items = [
                ("Disease", "#1D4ED8"),
                ("Protein", "#047857"),
                ("Gene", "#7C3AED"),
                ("Biological Process", "#C2410C"),
                ("Molecule", "#0E7490"),
                ("Technology", "#A16207"),
                ("Publication", "#475569"),
                ("Research Topic", "#BE185D"),
            ]
            legend_cols = st.columns(4)
            for index, (label, color) in enumerate(legend_items):
                with legend_cols[index % 4]:
                    st.markdown(
                        f'<span style="background:{color};color:white;'
                        f'padding:5px 10px;border-radius:6px;'
                        f'font-size:12px;">{label}</span>',
                        unsafe_allow_html=True
                    )

            st.markdown("### Interactive Research Structure")

            if valid_edges:
                st.graphviz_chart(
                    "\n".join(dot),
                    use_container_width=True
                )
            else:
                st.warning(
                    "Nodes were found, but no matching relationships "
                    "could be visualized."
                )

            with st.expander("Explore Nodes and Scientific Evidence", expanded=True):
                st.markdown("#### Biomedical Entities")
                st.dataframe(
                    [
                        {
                            "Entity": node_name(n),
                            "Type": (
                                n.get("node_type")
                                or n.get("entity_type")
                                or "OTHER"
                            ) if isinstance(n, dict) else "OTHER"
                        }
                        for n in nodes
                    ],
                    use_container_width=True,
                    hide_index=True
                )

                st.markdown("#### Evidence Explorer")

                evidence_rows = []

                for edge in edges:
                    if isinstance(edge, dict):
                        source = node_name(edge.get("source", ""))
                        target = node_name(edge.get("target", ""))
                        records = edge.get("evidence_records") or []

                        if records:
                            for record in records:
                                evidence_rows.append({
                                    "Source Entity": source,
                                    "Target Entity": target,
                                    "Relationship": record.get(
                                        "relationship",
                                        edge.get("relationship", "RELATED_TO")
                                    ),
                                    "Supporting Publication": record.get(
                                        "source_title", ""
                                    ),
                                    "Evidence Sentence": record.get(
                                        "evidence", ""
                                    ),
                                    "DOI": record.get("doi", "")
                                })
                        else:
                            evidence_rows.append({
                                "Source Entity": source,
                                "Target Entity": target,
                                "Relationship": edge.get(
                                    "relationship", "RELATED_TO"
                                ),
                                "Supporting Publication": edge.get(
                                    "source_title", ""
                                ),
                                "Evidence Sentence": edge.get("evidence", ""),
                                "DOI": edge.get("doi", "")
                            })

                    elif isinstance(edge, (list, tuple)) and len(edge) >= 2:
                        source = node_name(edge[0])
                        target = node_name(edge[1])
                        evidence_rows.append({
                            "Source Entity": source,
                            "Target Entity": target,
                            "Relationship": "RELATED_TO",
                            "Supporting Publication": "",
                            "Evidence Sentence": "",
                            "DOI": ""
                        })

                if evidence_rows:
                    st.caption(
                        f"{len(evidence_rows)} evidence records available"
                    )
                    st.dataframe(
                        evidence_rows,
                        use_container_width=True,
                        hide_index=True
                    )
                else:
                    st.info("No supporting evidence records available yet.")

        else:
            st.warning("No graph data available for this research.")

# AI DRUG REASONING
# --------------------------------------------------

elif page == "AI Drug Reasoning":

    st.markdown(
        '<div class="main-title">AI Drug Reasoning</div>',
        unsafe_allow_html=True
    )

    result = get_result()

    if not result:

        st.info("Run a research workflow first.")

    else:

        discovery = result.get("drug_discovery") or {}

        targets = safe_list(
            discovery.get("potential_targets")
        )

        st.markdown("### Potential Therapeutic Targets")

        if targets:

            target_df = pd.DataFrame([
                {
                    "Target": item.get("target"),
                    "Publications": item.get("publication_count"),
                    "Evidence": item.get("evidence_count"),
                    "Priority Score": item.get("priority_score"),
                    "Priority": item.get("priority_level")
                }
                for item in targets
            ])

            st.dataframe(
                target_df,
                use_container_width=True,
                hide_index=True
            )

            for item in targets:

                with st.expander(item.get("target", "Unknown target")):

                    st.write(
                        "**Priority score:**",
                        item.get("priority_score")
                    )

                    st.write(
                        "**Interpretation:**",
                        item.get("score_interpretation")
                    )

                    for source in safe_list(item.get("sources")):

                        st.markdown(
                            f"**Source:** {source.get('source_title', 'Unknown')}"
                        )

                        for sentence in safe_list(source.get("evidence")):
                            st.write("•", sentence)

                        if source.get("source_url"):
                            st.markdown(
                                f"[View source]({source['source_url']})"
                            )

        else:

            st.info(
                "No potential targets were extracted from the current evidence."
            )

        st.warning(
            discovery.get(
                "interpretation",
                "Literature-based priority scores are exploratory. "
                "They do not establish drug efficacy or clinical safety."
            )
        )


# --------------------------------------------------

# --------------------------------------------------
# RESEARCH REPORTS
# --------------------------------------------------


# --------------------------------------------------
# DRUG REPURPOSING
# --------------------------------------------------

elif page == "Drug Repurposing":

    st.markdown(
        '<div class="main-title">Drug Repurposing</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Explore existing drugs reported in '
        'scientific literature related to prioritized therapeutic targets.</div>',
        unsafe_allow_html=True
    )

    result = get_result()

    if not result:
        st.info("Run a research workflow first.")

    else:
        repurposing = result.get("drug_repurposing") or {}
        candidates = safe_list(repurposing.get("candidates"))

        col1, col2, col3 = st.columns(3)

        with col1:
            metric_card("Drug Mentions", len(candidates))

        with col2:
            metric_card(
                "Targets Covered",
                len(set(item.get("target") for item in candidates))
            )

        with col3:
            metric_card(
                "Research Question",
                result.get("query", "Not available")
            )

        st.markdown("---")
        st.markdown("### Literature-Derived Drug Candidates")

        if candidates:

            candidate_df = pd.DataFrame([
                {
                    "Drug": item.get("drug", "Unknown"),
                    "Target": item.get("target", "Unknown"),
                    "Year": item.get("year", ""),
                    "Publication": item.get("source_title", "")
                }
                for item in candidates
            ])

            st.dataframe(
                candidate_df,
                use_container_width=True,
                hide_index=True
            )

            st.markdown("### Supporting Scientific Evidence")

            for index, item in enumerate(candidates, start=1):

                with st.expander(
                    f"{index}. {item.get('drug', 'Unknown')} ? "
                    f"{item.get('target', 'Unknown')}"
                ):

                    st.write("**Evidence sentence**")
                    st.write(item.get("evidence_sentence", "Not available"))

                    st.write(
                        "**Publication:**",
                        item.get("source_title", "Not available")
                    )

                    st.write(
                        "**Year:**",
                        item.get("year", "Not available")
                    )

                    st.write(
                        "**Journal:**",
                        item.get("journal", "Not available")
                    )

                    st.caption(
                        item.get("evidence_status", "")
                    )

                    if item.get("doi"):
                        st.markdown(
                            f"[View DOI](https://doi.org/{item['doi']})"
                        )

                    if item.get("source_url"):
                        st.markdown(
                            f"[Read original publication]({item['source_url']})"
                        )

        else:
            st.info(
                "No drug mentions were extracted for the current research. "
                "Try another research question or retrieve more publications."
            )

        st.warning(
            repurposing.get(
                "interpretation",
                "Literature-derived mentions are exploratory research leads, "
                "not validated drug-target interactions or clinical recommendations."
            )
        )

        if repurposing.get("search_errors"):
            with st.expander("Literature search warnings"):
                st.json(repurposing["search_errors"])


elif page == "Research Reports":

    st.markdown(
        '<div class="main-title">Research Reports</div>',
        unsafe_allow_html=True
    )

    st.caption(
        "Evidence-grounded biomedical research analysis"
    )

    result = get_result()

    if not result:
        st.info("Complete a research workflow to generate your report.")

    else:
        import json

        literature = result.get("literature") or {}
        evidence = safe_list(result.get("evidence"))
        graph = result.get("knowledge_graph") or {}
        reasoning = result.get("reasoning") or {}
        discovery = result.get("drug_discovery") or {}
        validation = result.get("validation") or {}

        papers = safe_list(
            literature.get("papers")
            if isinstance(literature, dict) else []
        )

        targets = safe_list(discovery.get("potential_targets"))
        findings = safe_list(reasoning.get("findings"))

        st.markdown("---")
        st.markdown("## Research Overview")

        st.write("**Research Question:**", result.get("query", "N/A"))
        st.write(
            "**Research Objective:**",
            st.session_state.get("research_objective", "Not specified")
        )

        c1, c2, c3, c4 = st.columns(4)

        with c1:
            metric_card("Publications", len(papers))

        with c2:
            metric_card("Evidence Records", len(evidence))

        with c3:
            metric_card("Graph Nodes", graph.get("node_count", 0))

        with c4:
            metric_card("Research Findings", len(findings))

        st.markdown("---")
        st.markdown("## 1. Literature Review")

        if papers:
            for i, paper in enumerate(papers, 1):
                with st.expander(
                    f"{i}. {paper.get('title', 'Untitled publication')}"
                ):
                    st.write("**Year:**", paper.get("year", "N/A"))
                    st.write("**Journal:**", paper.get("journal", "N/A"))
                    st.write("**Authors:**", paper.get("authors", "N/A"))
                    st.write("**DOI:**", paper.get("doi", "N/A"))

                    if paper.get("abstract"):
                        st.write("**Abstract**")
                        st.write(paper["abstract"])

                    if paper.get("source_url"):
                        st.markdown(
                            f"[Read Original Publication]({paper['source_url']})"
                        )
        else:
            st.info("No publications available.")

        st.markdown("---")
        st.markdown("## 2. Potential Therapeutic Targets")

        if targets:
            target_data = [
                {
                    "Target": t.get("target", "N/A"),
                    "Publications": t.get("publication_count", 0),
                    "Evidence": t.get("evidence_count", 0),
                    "Priority Score": t.get("priority_score", 0),
                    "Priority": t.get("priority_level", "N/A")
                }
                for t in targets
            ]

            st.dataframe(
                pd.DataFrame(target_data),
                use_container_width=True,
                hide_index=True
            )

            for target in targets:
                with st.expander(
                    f"Evidence for {target.get('target', 'Unknown')}"
                ):
                    for source in safe_list(target.get("sources")):
                        st.write(
                            "**Publication:**",
                            source.get("source_title", "N/A")
                        )

                        for sentence in safe_list(source.get("evidence")):
                            st.write("?", sentence)

                        if source.get("source_url"):
                            st.markdown(
                                f"[View Source]({source['source_url']})"
                            )
        else:
            st.info("No potential targets identified.")

        st.caption(
            "Priority scores represent retrieved literature support, "
            "not experimentally established drug efficacy."
        )

        st.markdown("---")
        st.markdown("## 3. Research Findings")

        if findings:
            for i, finding in enumerate(findings, 1):
                with st.expander(f"Finding {i}"):
                    st.write(finding.get("finding", "N/A"))
                    st.write(
                        "**Source:**",
                        finding.get("source_title", "N/A")
                    )
                    st.write("**Year:**", finding.get("year", "N/A"))

                    if finding.get("source_url"):
                        st.markdown(
                            f"[Open Source]({finding['source_url']})"
                        )
        else:
            st.info("No findings available.")

        st.markdown("---")
        st.markdown("## 4. Knowledge Graph Summary")

        col1, col2 = st.columns(2)

        with col1:
            metric_card("Graph Nodes", graph.get("node_count", 0))

        with col2:
            metric_card("Relationships", graph.get("edge_count", 0))

        st.markdown("---")
        st.markdown("## 5. Validation Summary")

        if isinstance(validation, dict):
            for key, value in validation.items():
                if isinstance(value, (str, int, float, bool)):
                    st.write(
                        f"**{key.replace('_', ' ').title()}:**",
                        value
                    )

            with st.expander("Detailed validation information"):
                for key, value in validation.items():
                    st.markdown(f"**{key.replace('_', ' ').title()}**")
                    if isinstance(value, (list, dict)):
                        st.write(value)
        else:
            st.write(validation)

        st.markdown("---")
        st.markdown("## 6. Research Limitations")

        st.warning(
            "This report contains literature-derived findings and "
            "exploratory target prioritization. It does not establish "
            "biological causality, drug binding, therapeutic efficacy "
            "or clinical safety. Experimental validation is necessary."
        )

        st.markdown("---")
        st.markdown("## Export Report")

        report_json = json.dumps(
            result,
            indent=4,
            default=str
        )

        st.download_button(
            "Download Complete Research Data (JSON)",
            data=report_json,
            file_name="medigenesis_research_data.json",
            mime="application/json",
            use_container_width=True
        )
