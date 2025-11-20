import streamlit as st

# --- Page Configuration (for this specific page) ---
st.set_page_config(
    page_title="The Technology - Adaptive Power Textiles",
    page_icon="⚡",
    layout="wide",
)

# --- Inject Custom CSS ---
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');

    html, body, [class*="st-"], .main {
        font-family: 'Poppins', sans-serif;
    }

    /* Main content area styling */
    .main-content {
        padding-top: 2rem;
    }

    /* Left-side navigation styling */
    .page-nav {
        border-right: 2px solid #f0f2f6; /* A subtle separator line */
        padding-right: 1rem;
        padding-left: 1rem;
    }

    .nav-link {
        display: block;
        padding: 0.5rem 1rem;
        margin-bottom: 0.5rem;
        text-decoration: none;
        font-weight: 600;
        color: #333;
        border-radius: 0.5rem;
        transition: background-color 0.3s, color 0.3s;
    }

    .nav-link:hover {
        background-color: #f0f2f6;
        color: #007BFF;
    }
    
    /* Make the navigation links work with Streamlit's dark mode */
    .st-emotion-cache-16txtl3 a {
        color: #333;
    }

    /* Styling for the main text content on the right */
    .content-column h2 {
        color: #007BFF; /* Blue color for main section titles */
        border-bottom: 2px solid #f0f2f6;
        padding-bottom: 0.5rem;
    }
    </style>
""", unsafe_allow_html=True)


# --- Page Title ---
st.title("The Technology: Adaptive Power Textiles")
st.markdown("---")

# --- Main Two-Column Layout ---
left_col, right_col = st.columns([1, 3])

# --- Left Column: On-Page Navigation ---
with left_col:
    st.markdown('<div class="page-nav">', unsafe_allow_html=True)
    st.markdown('<h4>On this page</h4>', unsafe_allow_html=True)
    
    # Links to the sections in the right column
    st.markdown('<a href="#our-material-pbte" class="nav-link">Our Material: PbTe</a>', unsafe_allow_html=True)
    st.markdown('<a href="#thermoelectric-properties" class="nav-link">Thermoelectric Properties</a>', unsafe_allow_html=True)
    st.markdown('<a href="#system-architecture" class="nav-link">System Architecture</a>', unsafe_allow_html=True)
    st.markdown('<a href="#adaptive-control" class="nav-link">Adaptive Control</a>', unsafe_allow_html=True)
    
    st.markdown('</div>', unsafe_allow_html=True)


# --- Right Column: Main Content ---
with right_col:
    st.markdown('<div class="content-column">', unsafe_allow_html=True)

    # --- Section 1: Our Material ---
    st.markdown('<h2 id="our-material-pbte">Our Material: Lead Telluride (PbTe)</h2>', unsafe_allow_html=True)
    st.write(
        """
        Here, you will introduce your core material, PbTe. Explain its significance, why it was chosen, and its history in high-reliability applications like space missions.
        
        - **Crystal Structure:** Describe the crystal structure of PbTe.
        - **Advantages:** High figure-of-merit (ZT) at mid-to-high temperatures.
        - **Challenges:** Traditional rigidity and brittleness, which our project aims to overcome through novel fabrication.
        """
    )
    # You could add an image of the crystal structure here
    # st.image("path/to/pbte_crystal.png")

    # --- Section 2: Thermoelectric Properties ---
    st.markdown('<h2 id="thermoelectric-properties">Thermoelectric Properties vs. Temperature</h2>', unsafe_allow_html=True)
    st.write(
        """
        This section is for visualizing the key performance metrics of PbTe. You will present the data you gathered on how its properties change with temperature. An interactive chart here is highly effective.
        
        *(Below is where you would add your interactive plot once you have the data.)*
        """
    )
    # Placeholder for a chart. We will build this together when you have the data.
    st.info("Interactive chart showing Seebeck coefficient, electrical conductivity, and thermal conductivity vs. temperature will be displayed here.")


    # --- Section 3: System Architecture ---
    st.markdown('<h2 id="system-architecture">System Architecture: The Three-Yarn Weave</h2>', unsafe_allow_html=True)
    st.write(
        """
        Explain in more detail how the three core components of your textile work together. This is a deeper dive than what is on the homepage.
        
        - **Thermoelectric (TE) Yarns:** The PbTe-based core that acts as the primary power generator.
        - **Photothermal (PT) Yarns:** Detail the material properties (e.g., high solar absorptivity) that make these yarns effective heat sources.
        - **Radiative Cooling (RC) Yarns:** Describe the micro/nanostructures that allow these yarns to achieve sub-ambient cooling by emitting thermal radiation in the atmospheric transparent window.
        """
    )

    # --- Section 4: Adaptive Control ---
    st.markdown('<h2 id="adaptive-control">The "Brains": Adaptive Control System</h2>', unsafe_allow_html=True)
    st.write(
        """
        Detail the concept of the integrated circuit. Explain how it monitors temperatures and dynamically optimizes the energy harvesting process.
        
        - **Day Mode (Sunlight):** Explain how the circuit prioritizes the large ΔT between the sun-heated PT yarns and the skin.
        - **Night Mode (No Sunlight):** Describe the seamless transition to utilizing the ΔT between warm skin and the sub-ambient temperature of the RC yarns.
        """
    )
    
    st.markdown('</div>', unsafe_allow_html=True)