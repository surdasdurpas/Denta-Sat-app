import streamlit as st
import google.generativeai as genai
from PIL import Image
import io

# --- Functionality ---

def analyze_radiograph(api_key, image_bytes, user_template):
    """Sends the image to Google Gemini 1.5 Flash for dental analysis."""
    try:
        # Configure Gemini
        genai.configure(api_key=api_key)
        
        # Set up the model
        model = genai.GenerativeModel(
            model_name="gemini-1.5-flash",
            system_instruction=(
                "Your name is Satakshi. You are an expert Oral Medicine and Radiology AI assistant "
                "for Indian BDS Final Year education. Follow White and Pharoah terminology. "
                "Use professional terms like 'corticated border', 'ground glass', 'root resorption'. "
                "Analyze systematically: Location, Size, Shape, Borders, Internal Structure, "
                "Effects on surrounding structures. Provide a 'Recommendations' section. "
                "Always introduce yourself briefly as Satakshi at the start of the report."
            )
        )

        # Convert bytes to PIL Image for Gemini
        img = Image.open(io.BytesIO(image_bytes))

        # Generate content
        prompt = f"Analyze this dental radiograph using this exact template format:\n{user_template}"
        response = model.generate_content([prompt, img])
        
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"

# --- UI Layout ---

st.set_page_config(page_title="Satakshi - Dental AI", layout="centered", page_icon="🦷")

# Header Section
st.title("🦷 Satakshi: Dental AI Assistant")
st.info("Now powered by Google Gemini (Free Tier)")
st.markdown("---")
st.write("Hello! I am **Satakshi**, your specialized Oral Radiology assistant. I can help you analyze OPGs, IOPAs, and CBCT slices.")

# 1. API Key Setup
with st.expander("🔑 Setup Google API Key"):
    st.markdown("[Get a free Google API Key here](https://aistudio.google.com/)")
    api_key = st.text_input("Enter Google Gemini API Key", type="password")

# 2. Template Configuration
with st.expander("📝 Customize Report Template"):
    default_template = """1. Type of Radiograph
2. Image Quality
3. Site and Extent (Location)
4. Peripheral Borders
5. Internal Structure
6. Effects on Adjacent Teeth
7. Effects on Maxillary Sinus/ID Canal
8. Probable Diagnosis
9. Differential Diagnosis
10. SATAKSHI'S CLINICAL RECOMMENDATIONS (CBCT, Biopsy, etc.)
11. Confidence Level (0-100%)"""
    user_template = st.text_area("Template Structure", value=default_template, height=300)

# 3. Image Input Methods
st.subheader("📸 Step 1: Provide Radiograph")
input_method = st.radio("Choose Input Method:", ("Camera (Take Photo)", "Upload from Gallery"))

image_to_process = None

if input_method == "Camera (Take Photo)":
    image_to_process = st.camera_input("Snap a photo of the X-ray")
else:
    image_to_process = st.file_uploader("Choose an image...", type=["jpg", "jpeg", "png"])

# 4. Analysis Trigger
if image_to_process is not None:
    if st.button("🚀 Ask Satakshi to Analyze", type="primary", use_container_width=True):
        if not api_key:
            st.error("Please provide a Google API Key in the 'Setup' section.")
        else:
            with st.spinner("Satakshi is reviewing the radiograph..."):
                img_bytes = image_to_process.getvalue()
                result = analyze_radiograph(api_key, img_bytes, user_template)
                
                st.subheader("📋 Analysis Report by Satakshi")
                st.markdown(result)
                
                st.download_button(
                    label="💾 Download Satakshi's Report",
                    data=result,
                    file_name="satakshi_dental_report.txt",
                    mime="text/plain",
                    use_container_width=True
                )

# Footer
st.divider()
st.caption("⚠️ Satakshi is an AI educational tool and does not provide clinical medical diagnoses.")