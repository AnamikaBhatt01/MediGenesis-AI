
import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Knowledge Graph | MediGenesis AI",
    page_icon="🧬",
    layout="wide"
)

# --------------------------------------------------
# PAGE HEADER
# --------------------------------------------------

st.title("🧬 Biomedical Knowledge Graph")

st.caption(
    "Explore relationships between research topics, "
    "scientific publications and biomedical concepts."
)

st.divider()

# --------------------------------------------------
# RETRIEVE RESEARCH RESULTS
# --------------------------------------------------

result = st.session_state.get("research_result")

if not isinstance(result, dict) or not result:

    st.warning(
        "No research results available. "
        "Please run a research query from the main App first."
    )

    st.info(
        "Go to the main MediGenesis AI application, "
        "enter a disease or research question, "
        "and click Run Research."
    )

    st.stop()

# --------------------------------------------------
# EXTRACT KNOWLEDGE GRAPH DATA
# --------------------------------------------------

graph_data = result.get("knowledge_graph") or {}

if not isinstance(graph_data, dict):

    st.error("Invalid knowledge graph data.")

    st.stop()

nodes = graph_data.get("nodes") or []
edges = graph_data.get("edges") or []

if not isinstance(nodes, list):
    nodes = []

if not isinstance(edges, list):
    edges = []

# --------------------------------------------------
# GRAPH OVERVIEW
# --------------------------------------------------

st.subheader("📊 Graph Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Nodes",
    graph_data.get("node_count", len(nodes))
)

col2.metric(
    "Total Relationships",
    graph_data.get("edge_count", len(edges))
)

col3.metric(
    "Research Topic",
    result.get("query", "N/A")
)

st.divider()

# --------------------------------------------------
# CHECK GRAPH DATA
# --------------------------------------------------

if not nodes:

    st.info(
        "No knowledge graph nodes are available "
        "for this research query."
    )

    st.stop()

# --------------------------------------------------
# BUILD NETWORKX GRAPH
# --------------------------------------------------

G = nx.Graph()

for node in nodes:

    if not isinstance(node, dict):
        continue

    node_id = node.get("id")

    if node_id is None:
        continue

    attributes = node.get("attributes") or {}

    if not isinstance(attributes, dict):
        attributes = {}

    attributes.update({
        key: value
        for key, value in node.items()
        if key not in ("id", "attributes")
    })

    G.add_node(
        node_id,
        **attributes
    )

for edge in edges:

    if not isinstance(edge, dict):
        continue

    source = edge.get("source")
    target = edge.get("target")

    if source is None or target is None:
        continue

    attributes = edge.get("attributes") or {}

    if not isinstance(attributes, dict):
        attributes = {}

    attributes.update({
        key: value
        for key, value in edge.items()
        if key not in ("source", "target", "attributes")
    })

    G.add_edge(
        source,
        target,
        **attributes
    )

# --------------------------------------------------
# GRAPH VISUALIZATION
# --------------------------------------------------

st.subheader("🔬 Biomedical Research Structure")

if G.number_of_nodes() == 0:

    st.info("No valid graph nodes could be visualized.")

    st.stop()

fig, ax = plt.subplots(figsize=(15, 10))

positions = nx.spring_layout(
    G,
    seed=42,
    k=0.8
)

node_colors = []

for node in G.nodes:

    node_type = G.nodes[node].get(
        "node_type",
        ""
    )

    if node_type == "RESEARCH_TOPIC":

        node_colors.append("#E76F51")

    elif node_type == "PUBLICATION":

        node_colors.append("#457B9D")

    else:

        node_colors.append("#2A9D8F")

nx.draw_networkx(
    G,
    positions,
    ax=ax,
    node_color=node_colors,
    node_size=1400,
    font_size=7,
    font_weight="bold",
    edge_color="gray",
    width=1.2,
    with_labels=True
)

edge_labels = nx.get_edge_attributes(
    G,
    "relationship"
)

nx.draw_networkx_edge_labels(
    G,
    positions,
    edge_labels=edge_labels,
    font_size=6,
    ax=ax
)

ax.axis("off")

st.pyplot(
    fig,
    use_container_width=True
)

plt.close(fig)

# --------------------------------------------------
# GRAPH LEGEND
# --------------------------------------------------

st.subheader("🏷️ Graph Legend")

legend_col1, legend_col2, legend_col3 = st.columns(3)

legend_col1.markdown(
    "🟠 **Research Topic**"
)

legend_col2.markdown(
    "🔵 **Scientific Publication**"
)

legend_col3.markdown(
    "🟢 **Biomedical Concept**"
)

st.divider()

# --------------------------------------------------
# RELATIONSHIP EVIDENCE
# --------------------------------------------------

st.subheader("📚 Relationship Evidence")

if edges:

    for index, edge in enumerate(edges):

        if not isinstance(edge, dict):
            continue

        source = edge.get("source", "Unknown")
        target = edge.get("target", "Unknown")
        relationship = edge.get(
            "relationship",
            "Not specified"
        )

        with st.expander(
            f"{source} → {target}"
        ):

            st.write(
                "**Relationship:**",
                relationship
            )

            st.write(
                "**Description:**",
                edge.get(
                    "description",
                    "Not available"
                )
            )

            st.write(
                "**Evidence:**",
                edge.get("evidence") or "Not available"
            )

            st.write(
                "**Publication:**",
                edge.get("source_title") or "Not available"
            )

            st.write(
                "**DOI:**",
                edge.get("doi") or "Not available"
            )

else:

    st.info(
        "No relationships found for this research query."
    )

# --------------------------------------------------
# GRAPH SUMMARY
# --------------------------------------------------

st.divider()

st.subheader("📈 Graph Summary")

summary_col1, summary_col2 = st.columns(2)

summary_col1.metric(
    "Visualized Nodes",
    G.number_of_nodes()
)

summary_col2.metric(
    "Visualized Edges",
    G.number_of_edges()
)

st.caption(
    "MediGenesis AI | Evidence-Grounded Biomedical "
    "Knowledge Retrieval and Intelligent Reasoning"
)
