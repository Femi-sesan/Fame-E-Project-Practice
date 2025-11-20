import streamlit as st

# --- Page Configuration ---
st.set_page_config(
    page_title="Adaptive Power Textiles",
    page_icon="⚡",
    layout="wide",
)

# --- Custom CSS for Fonts and Styling (to match tegnology.dk) ---
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;600;700&display=swap');

    html, body, [class*="st-"], .main {
        font-family: 'Poppins', sans-serif;
    }
    
    /* Header and Navigation Styling */
    .header {
        display: flex;
        justify-content: space-between;
        align-items: center;
        padding-top: 1rem;
    }
    
    .nav-container {
        display: flex;
        justify-content: flex-end;
        align-items: center;
    }
    
    .nav-item {
        margin-left: 25px;
        font-size: 18px;
        font-weight: 600; /* Bolder font for nav items */
        text-decoration: none;
        color: #333;
        transition: color 0.3s;
    }
    
    .nav-item:hover {
        color: #007BFF; /* A highlight color on hover */
    }

    /* Clean up title area spacing */
    .st-emotion-cache-183lzff {
        padding-top: 2rem;
    }
    </style>
""", unsafe_allow_html=True)


# --- Header Section with Navigation ---
col1, col2 = st.columns([1, 3])

with col1:
    st.image("PROJECT IMG/logo.png", width=150)

with col2:
    # --- UPDATED NAVIGATION MENU ---
    st.markdown("""
    <div class="nav-container">
        <a href="#" class="nav-item">Home</a>
        <a href="#" class="nav-item">The Technology</a>
        <a href="#" class="nav-item">Our Research</a>
        <a href="#" class="nav-item">About Us</a>
        <a href="#" class="nav-item">Contact</a>
    </div>
    """, unsafe_allow_html=True)

# Main Title after the header
st.title("Adaptive Power Textiles")
st.markdown("### Engineering High-Efficiency Materials for a Dynamic World")


st.markdown("---")


# --- Hero Section ---
st.header("From Deep Space to Smart Textiles: Engineering High-Performance PbTe for Adaptive Wearable Power")
st.subheader("Conventional wearable electronics are limited by battery life. We are pioneering a new class of power-generating fabric by integrating proven, high-efficiency thermoelectric materials into an intelligent textile system designed for the dynamic, real-world environment.")
# Make sure your hero image is named 'hero_image.png' in the PROJECT IMG folder
st.image("PROJECT IMG/hero_image.png", caption="Our vision integrates materials trusted in space exploration into flexible, intelligent fabrics.")

st.markdown("<br>", unsafe_allow_html=True)

# --- The Challenge Section ---
with st.container():
    st.header("The Dilemma: Performance vs. Practicality")
    st.write("The advancement of wearable energy faces two fundamental challenges that have slowed progress:")
    
    col1, col2 = st.columns(2, gap="large")
    with col1:
        st.subheader("1. The Material Trade-Off")
        st.info("""
        High-performance inorganic materials like **Lead Telluride (PbTe)**—trusted for its excellent efficiency and reliability in demanding applications like NASA's deep space probes—are typically rigid and brittle. 
        Conversely, flexible organic materials often lack the power factor needed for meaningful energy harvesting.
        """)
    with col2:
        st.subheader("2. The System Failure")
        st.info("""
        As leading research emphasizes, focusing on a material's figure-of-merit (ZT) alone is insufficient. The ultimate performance is determined by a **total-system view**, including the critical management of heat transfer and parasitic resistances. 
        A static device designed for ideal lab conditions will always underperform in the real world.
        """)

st.markdown("---")

# --- Our Solution Section ---
st.header("A Dual Innovation: Advanced Materials in an Intelligent System")
st.write("Our project overcomes both hurdles with a holistic, two-part solution that addresses the material core and the system architecture simultaneously.")

col1, col2 = st.columns(2, gap="large")
with col1:
    st.image("PROJECT IMG/solution_diagram.png")
with col2:
    st.subheader("The Material Core: The 'What'")
    st.write("Our architecture is built on the proven performance of **Lead Telluride (PbTe)**. Our core innovation is developing novel, yarn-based fabrication strategies that capture the high ZT of this powerful material without sacrificing the flexibility and comfort essential for a true wearable device.")
    st.subheader("The Adaptive System: The 'How'")
    st.write("We embed our PbTe yarns into a 'smart textile' that actively manages thermal energy, treating body heat, sunlight, and radiative cooling not as challenges, but as a portfolio of energy assets to be managed for maximum, continuous power output.")
    
st.markdown("---")

# --- How It Works Section ---
st.header("How It Works: A Dynamic, Multi-Source Architecture")
st.write("The fabric is woven from three distinct, engineered yarn types, all managed by an integrated, adaptive control circuit. This unique structure solves the static design problem by intelligently switching its operational mode based on real-time environmental conditions.")

col1, col2, col3 = st.columns(3, gap="medium")
with col1:
    st.subheader("⚡ Thermoelectric (TE) Yarns")
    st.write("The core power generators, built upon high-performance PbTe-based materials, converting heat directly into electricity.")
with col2:
    st.subheader("☀️ Photothermal (PT) Yarns")
    st.write("Woven into the outer surface to efficiently absorb solar energy, creating a powerful heat source during daylight hours.")
with col3:
    st.subheader("❄️ Radiative Cooling (RC) Yarns")
    st.write("Engineered with specific microstructures to passively cool below ambient temperature, providing an enhanced 'cold side' for continuous power generation.")

st.markdown("---")

# --- The Vision Section ---
st.header("The Vision: A Data-Driven Approach to Wearable Power")
col1, col2 = st.columns([2, 1])
with col1:
    st.write("""
    For the emerging Internet of Things (IoT) and the next generation of wearable electronics, batteries are not a viable long-term solution. Our 'Adaptive Power Textiles' project addresses this critical need, creating a clear path toward truly autonomous devices.

    Our vision is grounded in a modern, data-driven methodology. By leveraging public datasets and advanced machine learning models for material discovery, our phased roadmap is not just an idea, but a feasible, scientifically-rigorous plan to define the next generation of wearable energy:
    - **Phase 1:** System Modeling and Feasibility Analysis
    - **Phase 2:** Conceptual Design and Material Selection
    - **Phase 3:** Interactive Presentation and Visualization
    """)
with col2:
    st.image("PROJECT IMG/roadmap_image.png")

st.markdown("---")

# --- Contact Section ---
st.header("Get in Touch")
st.write("We believe this holistic approach is the necessary next step for wearable energy harvesting. If you're interested in learning more or collaborating, please reach out to us.")

with st.form("contact_form"):
    name = st.text_input("Your Name")
    email = st.text_input("Your Email")
    message = st.text_area("Your Message")
    submit_button = st.form_submit_button("Send")

    if submit_button:
        st.success("Thank you for your interest! We will be in touch shortly.")

# --- Footer ---
st.markdown("---")
st.write("© 2025 Adaptive Power Textiles Project | A new vision for wearable energy.")