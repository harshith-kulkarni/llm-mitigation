"""
AI Detection Web Application
Main Streamlit Application Entry Point
"""

import streamlit as st
import sys
import os
import requests
import time
from datetime import datetime
from dotenv import load_dotenv
from streamlit_option_menu import option_menu

# Add the current directory to Python path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Load environment variables
load_dotenv('.env.local')

# Import database and auth components
from components.auth import get_auth_manager
from components.database import get_results_manager

# Page configuration
st.set_page_config(
    page_title="AI Detection Platform",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Professional CSS styling
st.markdown("""
<style>
    /* Import Inter font */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Global Styles */
    .stApp {
        font-family: 'Inter', sans-serif;
        background-color: #ffffff;
        color: #1e293b;
    }
    
    /* Hide Streamlit branding but keep sidebar controls */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Completely hide sidebar toggle button and lock sidebar open */
    .css-1d391kg .css-1v0mbdj,
    .css-1cypcdb .css-1v0mbdj,
    section[data-testid="stSidebar"] .css-1v0mbdj,
    .css-1d391kg .css-1v0mbdj button,
    .css-1cypcdb .css-1v0mbdj button,
    section[data-testid="stSidebar"] .css-1v0mbdj button,
    button[kind="header"],
    button[data-testid="baseButton-header"],
    button[data-testid="collapsedControl"] {
        display: none !important;
        visibility: hidden !important;
        opacity: 0 !important;
    }
    
    /* Force sidebar to always be visible and prevent collapse */
    .css-1d391kg,
    .css-1cypcdb,
    section[data-testid="stSidebar"] {
        min-width: 280px !important;
        width: 280px !important;
        max-width: 280px !important;
        transform: none !important;
        transition: none !important;
    }
    
    /* Ensure sidebar cannot be collapsed */
    .css-1d391kg[data-testid="stSidebar"],
    .css-1cypcdb[data-testid="stSidebar"] {
        position: relative !important;
        left: 0 !important;
        transform: translateX(0) !important;
    }
    
    .main-header {
        font-size: 2rem;
        font-weight: 600;
        text-align: center;
        color: #1e293b;
        margin-bottom: 2rem;
        letter-spacing: -0.3px;
    }
    
    .stButton > button {
        background-color: #4F46E5;
        color: white;
        border: none;
        border-radius: 6px;
        padding: 0.75rem 1rem;
        font-weight: 500;
        font-size: 0.875rem;
        transition: all 0.2s ease;
        width: 100%;
        height: 3em;
    }
    
    .stButton > button:hover {
        background-color: #3730A3;
    }
    
    .success-box {
        padding: 1rem;
        border-radius: 6px;
        background-color: #f0fdf4;
        border: 1px solid #bbf7d0;
        color: #166534;
        margin: 1rem 0;
    }
    
    .error-box {
        padding: 1rem;
        border-radius: 6px;
        background-color: #fef2f2;
        border: 1px solid #fecaca;
        color: #dc2626;
        margin: 1rem 0;
    }
    
    .info-box {
        padding: 1rem;
        border-radius: 6px;
        background-color: #eff6ff;
        border: 1px solid #bfdbfe;
        color: #1d4ed8;
        margin: 1rem 0;
    }
    
    /* Input fields */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {
        border-radius: 6px;
        border: 1px solid #e2e8f0;
        font-family: 'Inter', sans-serif;
        background-color: #ffffff;
    }
    
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: #4F46E5;
        box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.1);
    }
    
    /* Professional Sidebar with Better Space Management */
    .css-1d391kg, .css-1cypcdb, section[data-testid="stSidebar"] {
        background: #ffffff;
        border-right: 1px solid #e2e8f0;
        box-shadow: none;
    }
    
    /* Sidebar content spacing - don't override display or height */
    .css-1d391kg .block-container {
        padding-top: 0;
        padding-bottom: 1rem;
        padding-left: 1rem;
        padding-right: 1rem;
    }
    

    
    /* Hide default sidebar elements */
    .css-1d391kg .stSelectbox,
    .css-1d391kg .stRadio {
        display: none;
    }
    
    /* Clean sidebar buttons */
    .css-1d391kg .stButton > button {
        background: #4F46E5;
        color: white;
        border: none;
        border-radius: 6px;
        padding: 0.75rem 1rem;
        font-weight: 500;
        font-size: 0.875rem;
        transition: all 0.2s ease;
        margin: 0;
        width: 100%;
    }
    
    .css-1d391kg .stButton > button:hover {
        background: #3730A3;
    }
    
    /* Remove dividers */
    .css-1d391kg hr {
        display: none;
    }
    
    /* Ensure main content adjusts properly */
    .main .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
        max-width: none;
    }
    
    /* Metrics */
    [data-testid="metric-container"] {
        background-color: #ffffff;
        border: 1px solid #e2e8f0;
        padding: 1rem;
        border-radius: 6px;
        box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05);
    }
    

</style>
""", unsafe_allow_html=True)

# Add JavaScript to completely disable sidebar toggle
st.markdown("""
<script>
setTimeout(function() {
    // Hide all toggle buttons and prevent sidebar collapse
    const toggleButtons = document.querySelectorAll('[data-testid="stSidebar"] .css-1v0mbdj, .css-1d391kg .css-1v0mbdj, .css-1cypcdb .css-1v0mbdj, button[data-testid="collapsedControl"]');
    toggleButtons.forEach(element => {
        if (element) {
            element.style.display = 'none';
            element.style.visibility = 'hidden';
            element.style.opacity = '0';
            element.style.pointerEvents = 'none';
        }
    });
    
    // Force sidebar to stay open
    const sidebar = document.querySelector('[data-testid="stSidebar"]');
    if (sidebar) {
        sidebar.style.minWidth = '280px';
        sidebar.style.width = '280px';
        sidebar.style.maxWidth = '280px';
        sidebar.style.transform = 'none';
        sidebar.style.left = '0';
        sidebar.style.position = 'relative';
    }
}, 100);

// Run again after a longer delay to catch any late-loading elements
setTimeout(function() {
    const toggleButtons = document.querySelectorAll('[data-testid="stSidebar"] .css-1v0mbdj, .css-1d391kg .css-1v0mbdj, .css-1cypcdb .css-1v0mbdj, button[data-testid="collapsedControl"]');
    toggleButtons.forEach(element => {
        if (element) {
            element.remove(); // Completely remove toggle elements
        }
    });
}, 1000);
</script>
""", unsafe_allow_html=True)

# API Configuration
API_BASE_URL = os.getenv('NGROK_API_URL', 'http://127.0.0.1:5000')
if API_BASE_URL == 'https://your-ngrok-url.ngrok.io':
    API_BASE_URL = 'http://127.0.0.1:5000'  # Fallback to localhost if not configured

def call_api(endpoint, data=None, files=None):
    """Make API calls to Flask backend with error handling"""
    try:
        url = f"{API_BASE_URL}{endpoint}"
        
        if files:
            # For file uploads, don't set content-type header, let requests handle it
            response = requests.post(url, files=files, timeout=60)
        elif data:
            response = requests.post(url, json=data, timeout=30)
        else:
            response = requests.get(url, timeout=10)
        
        response.raise_for_status()
        return {"success": True, "data": response.json()}
        
    except requests.exceptions.ConnectionError:
        return {"success": False, "error": "Unable to connect to AI detection service. Please ensure the Flask backend is running at " + API_BASE_URL}
    except requests.exceptions.Timeout:
        return {"success": False, "error": "Request timed out. The analysis is taking longer than expected."}
    except requests.exceptions.HTTPError as e:
        return {"success": False, "error": f"HTTP error {e.response.status_code}: {e.response.text}"}
    except requests.exceptions.RequestException as e:
        return {"success": False, "error": f"API request failed: {str(e)}"}
    except Exception as e:
        return {"success": False, "error": f"Unexpected error: {str(e)}"}

def store_detection_result(model_type, result_data, processing_time=None):
    """Store detection result in database"""
    try:
        if st.session_state.get('authenticated') and st.session_state.get('user_email'):
            results_manager = get_results_manager()
            
            # Extract result and confidence from API response
            if model_type == "text":
                result = result_data.get("label", "Unknown")
                confidence = result_data.get("probability", 0) * 100
            elif model_type == "image":
                result = "AI Generated" if result_data.get("is_ai_generated", False) else "Human Made"
                confidence = result_data.get("fake_score", 0) * 10  # Convert to percentage-like score
            elif model_type in ["video", "face"]:
                if "is_ai_generated" in result_data:
                    result = "AI Generated" if result_data.get("is_ai_generated", False) else "Human Made"
                    confidence = result_data.get("average_score", 0) * 10
                else:
                    result = result_data.get("prediction", "Unknown")
                    confidence = result_data.get("confidence", 0) * 100
            else:
                result = "Unknown"
                confidence = 0
            
            # Store in database
            results_manager.store_detection_result(
                user_email=st.session_state.user_email,
                model_type=model_type,
                result=result,
                confidence=confidence,
                raw_response=result_data,
                processing_time=processing_time
            )
    except Exception as e:
        st.error(f"Failed to store result: {str(e)}")

def main():
    """Main application function"""
    
    # Initialize session state
    if 'authenticated' not in st.session_state:
        st.session_state.authenticated = False
    if 'user_email' not in st.session_state:
        st.session_state.user_email = None
    if 'access_token_validated' not in st.session_state:
        st.session_state.access_token_validated = False
    if 'current_page' not in st.session_state:
        st.session_state.current_page = 'login'

    # Professional Sidebar with Better Space Utilization
    with st.sidebar:
        # Compact header
        st.markdown("""
        <div style="
            text-align: center;
            padding: 1rem 0;
            margin: -1rem -1rem 1rem -1rem;
            background: #ffffff;
            border-bottom: 1px solid #e2e8f0;
        ">
            <div style="
                width: 32px;
                height: 32px;
                background: #4F46E5;
                border-radius: 6px;
                margin: 0 auto 0.5rem auto;
                display: flex;
                align-items: center;
                justify-content: center;
                color: white;
                font-weight: 700;
                font-size: 14px;
            ">
                AI
            </div>
            <div style="
                font-size: 0.9rem;
                font-weight: 600;
                color: #1e293b;
            ">Detection Platform</div>
        </div>
        """, unsafe_allow_html=True)
        
        if not st.session_state.authenticated:
            # Authentication Menu
            auth_selected = option_menu(
                menu_title=None,
                options=["Login", "Sign Up"],
                icons=["box-arrow-in-right", "person-plus"],
                default_index=0 if st.session_state.current_page == 'login' else 1,
                orientation="vertical",
                styles={
                    "container": {"padding": "0!important", "background-color": "transparent"},
                    "icon": {"color": "#64748b", "font-size": "16px"},
                    "nav-link": {
                        "font-size": "14px", "text-align": "left", "margin": "2px 0px",
                        "padding": "10px 14px", "border-radius": "6px", "color": "#64748b",
                        "background-color": "transparent", "border": "none", "font-weight": "500"
                    },
                    "nav-link-selected": {"background-color": "#4F46E5", "color": "white"}
                }
            )
            
            if auth_selected:
                new_page = auth_selected.lower().replace(" ", "_")
                if st.session_state.current_page != new_page:
                    st.session_state.current_page = new_page
                    st.rerun()
        else:
            # Main Navigation - More compact
            nav_options = ["Dashboard", "Run Models", "Links & Info"]
            nav_icons = ["grid", "cpu", "info-circle"]
            
            current_index = 0
            if st.session_state.current_page == 'run_models':
                current_index = 1
            elif st.session_state.current_page == 'links_and_info':
                current_index = 2
            
            nav_selected = option_menu(
                menu_title=None,
                options=nav_options,
                icons=nav_icons,
                default_index=current_index,
                orientation="vertical",
                styles={
                    "container": {"padding": "0!important", "background-color": "transparent"},
                    "icon": {"color": "#64748b", "font-size": "16px"},
                    "nav-link": {
                        "font-size": "14px", "text-align": "left", "margin": "2px 0px",
                        "padding": "10px 14px", "border-radius": "6px", "color": "#64748b",
                        "background-color": "transparent", "border": "none", "font-weight": "500"
                    },
                    "nav-link-selected": {"background-color": "#4F46E5", "color": "white"}
                }
            )
            
            if nav_selected:
                new_page = nav_selected.lower().replace(" ", "_").replace("&", "and")
                if st.session_state.current_page != new_page:
                    st.session_state.current_page = new_page
                    st.rerun()
            
            # Push user info to bottom with flexbox-like spacing
            st.markdown("<div style='flex: 1; min-height: 200px;'></div>", unsafe_allow_html=True)
            
            # Clean User Info at Bottom
            user_email = st.session_state.user_email
            user_name = user_email.split('@')[0] if user_email else "User"
            
            # Display email clearly
            st.markdown(f"""
            <div style="
                padding: 0.75rem;
                background: #f8fafc;
                border: 1px solid #e2e8f0;
                border-radius: 6px;
                margin-bottom: 0.75rem;
            ">
                <div style="
                    font-size: 13px;
                    font-weight: 600;
                    color: #1e293b;
                    margin-bottom: 4px;
                ">
                    {user_name}
                </div>
                <div style="
                    font-size: 11px;
                    color: #64748b;
                    word-break: break-all;
                    line-height: 1.3;
                ">
                    {user_email}
                </div>
            </div>
            """, unsafe_allow_html=True)
            
            # Sign Out Button
            if st.button("Sign Out", key="logout_btn", type="primary", use_container_width=True):
                for key in list(st.session_state.keys()):
                    del st.session_state[key]
                st.rerun()

    # Route to appropriate page
    if st.session_state.current_page == 'login':
        show_login_page()
    elif st.session_state.current_page == 'sign_up':
        show_signup_page()
    elif st.session_state.current_page == 'dashboard':
        show_dashboard_page()
    elif st.session_state.current_page == 'run_models':
        show_models_page()
    elif st.session_state.current_page == 'links_and_info':
        show_links_page()

def show_login_page():
    """Display login page"""
    st.markdown('<h1 class="main-header">Login to AI Detection Platform</h1>', unsafe_allow_html=True)
    
    with st.container():
        col1, col2, col3 = st.columns([1, 2, 1])
        
        with col2:
            with st.form("login_form"):
                st.markdown("### Enter your credentials")
                
                email = st.text_input("Email or Username", placeholder="Enter your email or username")
                password = st.text_input("Password", type="password", placeholder="Enter your password")
                
                login_btn = st.form_submit_button("Login", width="stretch")
                
                if login_btn:
                    if email and password:
                        # Use real authentication
                        auth_manager = get_auth_manager()
                        result = auth_manager.login_user(email, password)
                        
                        if result["success"]:
                            st.session_state.authenticated = True
                            st.session_state.user_email = email
                            st.session_state.user_data = result["user"]
                            st.session_state.jwt_token = result["jwt_token"]
                            st.session_state.current_page = 'dashboard'
                            st.success("Login successful! Redirecting to dashboard...")
                            st.rerun()
                        else:
                            st.error(result["message"])
                    else:
                        st.error("Please fill in all fields")

def show_signup_page():
    """Display signup page"""
    st.markdown('<h1 class="main-header">Sign Up for AI Detection Platform</h1>', unsafe_allow_html=True)
    
    with st.container():
        col1, col2, col3 = st.columns([1, 2, 1])
        
        with col2:
            with st.form("signup_form"):
                st.markdown("### Create your account")
                
                name = st.text_input("Full Name", placeholder="Enter your full name")
                email = st.text_input("Email", placeholder="Enter your email address")
                password = st.text_input("Password", type="password", placeholder="Create a strong password")
                confirm_password = st.text_input("Confirm Password", type="password", placeholder="Confirm your password")
                
                signup_btn = st.form_submit_button("Create Account", width="stretch")
            
            # Handle form submission outside the form
            if signup_btn:
                if name and email and password and confirm_password:
                    if password == confirm_password:
                        # Use real signup logic
                        auth_manager = get_auth_manager()
                        result = auth_manager.signup_user(name, email, password)
                        
                        if result["success"]:
                            # Store in session state to persist the token display
                            st.session_state.signup_success = True
                            st.session_state.generated_token = result["access_token"]
                            st.session_state.new_user_email = email
                            
                            st.success("Account created successfully!")
                        else:
                            st.error(result["message"])
                        
                    else:
                        st.error("Passwords do not match")
                else:
                    st.error("Please fill in all fields")
            
            # Display access token if signup was successful
            if hasattr(st.session_state, 'signup_success') and st.session_state.signup_success:
                st.markdown('<div class="success-box">', unsafe_allow_html=True)
                st.markdown("### Your Access Token")
                st.markdown("**Save this token safely! You'll need it to run AI models.**")
                st.code(st.session_state.generated_token, language=None)
                st.markdown("</div>", unsafe_allow_html=True)
                
                # Copy button outside the form
                col_a, col_b = st.columns([1, 1])
                with col_a:
                    if st.button("Copy Access Token", key="copy_token"):
                        st.info("Access token copied to clipboard! (Feature to be implemented)")
                
                with col_b:
                    if st.button("Continue to Login", key="goto_login"):
                        # Clear signup state and go to login
                        st.session_state.signup_success = False
                        st.session_state.current_page = 'login'
                        st.rerun()

def show_dashboard_page():
    """Display dashboard with analytics"""
    st.markdown('<h1 class="main-header">Analytics Dashboard</h1>', unsafe_allow_html=True)
    
    # Check if user needs to validate access token
    if not st.session_state.access_token_validated:
        show_access_token_validation()
        return
    
    # Check API status
    api_status = call_api("/")
    if api_status["success"]:
        st.success(f"AI Detection API is running at {API_BASE_URL}")
    else:
        st.error(f"AI Detection API is not accessible: {api_status['error']}")
        st.info("Please ensure the Flask backend (llmdetection.py) is running before using the models.")
    
    # Get real data from MongoDB
    results_manager = get_results_manager()
    analytics = results_manager.get_user_analytics(st.session_state.user_email)
    recent_detections = results_manager.get_recent_detections(st.session_state.user_email, limit=10)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### Detection Results Overview")
        
        if analytics["success"] and analytics["analytics"]["total"] > 0:
            import plotly.express as px
            import pandas as pd
            
            # Real data from database
            data = {
                'Category': ['AI Generated', 'Human Made'],
                'Count': [analytics["analytics"]["ai_count"], analytics["analytics"]["human_count"]],
                'Percentage': [analytics["analytics"]["ai_percentage"], analytics["analytics"]["human_percentage"]]
            }
            df = pd.DataFrame(data)
            
            # Create pie chart
            fig = px.pie(df, values='Count', names='Category', 
                        title='AI vs Human Content Detection Results',
                        color_discrete_map={'AI Generated': '#ef4444', 'Human Made': '#22c55e'})
            
            fig.update_traces(textposition='inside', textinfo='percent+label')
            fig.update_layout(height=400)
            
            st.plotly_chart(fig, width="stretch")
        else:
            st.info("No detection data available yet. Start using the models to see your analytics!")
            
            # Show placeholder chart
            import plotly.express as px
            import pandas as pd
            
            data = {
                'Category': ['No Data'],
                'Count': [1],
                'Percentage': [100]
            }
            df = pd.DataFrame(data)
            
            fig = px.pie(df, values='Count', names='Category', 
                        title='AI vs Human Content Detection Results',
                        color_discrete_map={'No Data': '#e5e7eb'})
            
            fig.update_traces(textposition='inside', textinfo='label')
            fig.update_layout(height=400)
            
            st.plotly_chart(fig, width="stretch")
    
    with col2:
        st.markdown("### Recent Detections")
        
        if recent_detections:
            # Convert to DataFrame for display
            import pandas as pd
            recent_df = pd.DataFrame(recent_detections)
            st.dataframe(recent_df, width="stretch")
        else:
            st.info("No recent detections found. Start analyzing content to see results here!")
        
        # Real statistics from database
        st.markdown("### Statistics")
        if analytics["success"]:
            stats = analytics["analytics"]
            st.metric("Total Detections", str(stats["total"]))
            st.metric("AI Generated", f"{stats['ai_count']} ({stats['ai_percentage']:.1f}%)")
            st.metric("Human Made", f"{stats['human_count']} ({stats['human_percentage']:.1f}%)")
        else:
            st.metric("Total Detections", "0")
            st.metric("AI Generated", "0 (0%)")
            st.metric("Human Made", "0 (0%)")

def show_models_page():
    """Display model runner interface"""
    st.markdown('<h1 class="main-header">Run AI Detection Models</h1>', unsafe_allow_html=True)
    
    # Check if user needs to validate access token
    if not st.session_state.access_token_validated:
        show_access_token_validation()
        return
    
    # Model selection tabs
    tab1, tab2, tab3 = st.tabs(["Text Detection", "Image Detection", "Video Detection"])
    
    with tab1:
        st.markdown("### Analyze Text for AI Generation")
        
        text_input = st.text_area(
            "Enter text to analyze:",
            placeholder="Paste or type the text you want to analyze for AI generation...",
            height=200
        )
        
        col1, col2 = st.columns([3, 1])
        with col2:
            if st.button("Analyze Text", key="analyze_text", width="stretch"):
                if text_input.strip():
                    start_time = time.time()
                    with st.spinner("Analyzing text with AI detection model..."):
                        # Call real API
                        api_result = call_api("/detect_text", data={"text": text_input})
                        processing_time = time.time() - start_time
                        
                        if api_result["success"]:
                            result_data = api_result["data"]
                            
                            # Store result in database
                            store_detection_result("text", result_data, processing_time)
                            
                            st.success("Analysis Complete!")
                            
                            # Display results
                            col_a, col_b = st.columns(2)
                            with col_a:
                                st.metric("Result", result_data.get("label", "Unknown"))
                            with col_b:
                                confidence = result_data.get("probability", 0) * 100
                                st.metric("Confidence", f"{confidence:.1f}%")
                            
                            st.markdown("**Analysis Details:**")
                            if "AI-generated" in result_data.get("label", ""):
                                st.info("This text shows patterns consistent with AI-generated content based on linguistic analysis.")
                            else:
                                st.info("This text appears to be human-written based on linguistic patterns.")
                        else:
                            st.error(f"Analysis failed: {api_result['error']}")
                else:
                    st.error("Please enter some text to analyze")
    
    with tab2:
        st.markdown("### Analyze Image for AI Generation")
        
        uploaded_image = st.file_uploader(
            "Upload an image to analyze:",
            type=['jpg', 'jpeg', 'png', 'bmp'],
            help="Supported formats: JPG, JPEG, PNG, BMP"
        )
        
        if uploaded_image:
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.image(uploaded_image, caption="Uploaded Image", width="stretch")
            
            with col2:
                if st.button("Analyze Image", key="analyze_image", width="stretch"):
                    start_time = time.time()
                    with st.spinner("Analyzing image with AI detection model..."):
                        # Prepare file for API
                        files = {"image": ("image.jpg", uploaded_image.getvalue(), uploaded_image.type)}
                        
                        # Call real API
                        api_result = call_api("/detect_image", files=files)
                        processing_time = time.time() - start_time
                        
                        if api_result["success"]:
                            result_data = api_result["data"]
                            
                            # Store result in database
                            store_detection_result("image", result_data, processing_time)
                            
                            st.success("Analysis Complete!")
                            
                            # Display results
                            is_ai = result_data.get("is_ai_generated", False)
                            result_label = "AI Generated" if is_ai else "Human Made"
                            fake_score = result_data.get("fake_score", 0)
                            
                            col_a, col_b, col_c = st.columns(3)
                            with col_a:
                                st.metric("Result", result_label)
                            with col_b:
                                st.metric("Fake Score", f"{fake_score:.1f}")
                            with col_c:
                                threshold = result_data.get("threshold", 10.0)
                                st.metric("Threshold", f"{threshold:.1f}")
                            
                            st.markdown("**Analysis Details:**")
                            if is_ai:
                                st.info(f"This image appears to be AI-generated. Fake score ({fake_score:.1f}) exceeds threshold ({threshold:.1f}).")
                            else:
                                st.info(f"This image appears to be authentic. Fake score ({fake_score:.1f}) is below threshold ({threshold:.1f}).")
                        else:
                            st.error(f"Analysis failed: {api_result['error']}")
    
    with tab3:
        st.markdown("### Analyze Video for AI Generation")
        
        uploaded_video = st.file_uploader(
            "Upload a video to analyze:",
            type=['mp4', 'avi', 'mov', 'mkv'],
            help="Supported formats: MP4, AVI, MOV, MKV"
        )
        
        if uploaded_video:
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.video(uploaded_video)
            
            with col2:
                detection_type = st.selectbox(
                    "Detection Method:",
                    ["Face-based Detection", "Content-based Detection"]
                )
                
                if st.button("Analyze Video", key="analyze_video", width="stretch"):
                    start_time = time.time()
                    with st.spinner("Analyzing video... This may take a few minutes."):
                        # Prepare file for API
                        files = {"video": ("video.mp4", uploaded_video.getvalue(), uploaded_video.type)}
                        
                        # Choose endpoint based on detection type
                        endpoint = "/detect_face" if detection_type == "Face-based Detection" else "/detect_video"
                        
                        # Call real API
                        api_result = call_api(endpoint, files=files)
                        processing_time = time.time() - start_time
                        
                        if api_result["success"]:
                            result_data = api_result["data"]
                            
                            # Store result in database
                            model_type = "face" if detection_type == "Face-based Detection" else "video"
                            store_detection_result(model_type, result_data, processing_time)
                            
                            st.success("Analysis Complete!")
                            
                            # Display results based on detection type
                            if detection_type == "Face-based Detection":
                                is_ai = result_data.get("is_ai_generated", False)
                                avg_score = result_data.get("average_score", 0)
                                
                                col_a, col_b = st.columns(2)
                                with col_a:
                                    result_label = "AI Generated" if is_ai else "Human Made"
                                    st.metric("Result", result_label)
                                with col_b:
                                    st.metric("Average Score", f"{avg_score:.1f}")
                                
                                st.markdown("**Analysis Details:**")
                                st.info(f"Face-based analysis complete. Average score: {avg_score:.1f}. Video analyzed using facial feature consistency.")
                            else:
                                prediction = result_data.get("prediction", "Unknown")
                                confidence = result_data.get("confidence", 0) * 100
                                
                                col_a, col_b = st.columns(2)
                                with col_a:
                                    st.metric("Result", prediction)
                                with col_b:
                                    st.metric("Confidence", f"{confidence:.1f}%")
                                
                                st.markdown("**Analysis Details:**")
                                st.info(f"Content-based analysis using EfficientNet-GRU architecture. Video shows patterns consistent with {prediction.lower()} content.")
                        else:
                            st.error(f"Analysis failed: {api_result['error']}")

def show_links_page():
    """Display links and information page"""
    st.markdown('<h1 class="main-header">Links & Information</h1>', unsafe_allow_html=True)
    
    tab1, tab2, tab3 = st.tabs(["Model Usage", "Technology Stack", "GitHub & Resources"])
    
    with tab1:
        st.markdown("### How to Use Our AI Detection Models")
        
        st.markdown("#### Text Detection API")
        st.code("""
import requests

url = "https://your-ngrok-url.ngrok.io/detect_text"
data = {"text": "Your text to analyze here"}
response = requests.post(url, json=data)
result = response.json()
print(f"Result: {result['label']}, Confidence: {result['probability']}")
        """, language="python")
        
        st.markdown("#### Image Detection API")
        st.code("""
import requests

url = "https://your-ngrok-url.ngrok.io/detect_image"
with open("your_image.jpg", "rb") as image_file:
    files = {"image": image_file}
    response = requests.post(url, files=files)
    result = response.json()
    print(f"AI Generated: {result['is_ai_generated']}, Score: {result['fake_score']}")
        """, language="python")
        
        st.markdown("#### Video Detection API")
        st.code("""
import requests

# Face-based detection
url = "https://your-ngrok-url.ngrok.io/detect_face"
with open("your_video.mp4", "rb") as video_file:
    files = {"video": video_file}
    response = requests.post(url, files=files)
    result = response.json()
    print(f"AI Generated: {result['is_ai_generated']}, Score: {result['average_score']}")

# Content-based detection  
url = "https://your-ngrok-url.ngrok.io/detect_video"
with open("your_video.mp4", "rb") as video_file:
    files = {"video": video_file}
    response = requests.post(url, files=files)
    result = response.json()
    print(f"Prediction: {result['prediction']}, Confidence: {result['confidence']}")
        """, language="python")
    
    with tab2:
        st.markdown("### Technology Stack")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### Backend Technologies")
            st.markdown("""
            - **Python** - Core programming language
            - **Flask** - Web API framework
            - **PyTorch** - Deep learning framework
            - **Transformers** - Hugging Face library
            - **MongoDB** - Database for user data
            - **Ngrok** - Public API tunneling
            """)
            
            st.markdown("#### AI Models")
            st.markdown("""
            - **FaceNet (InceptionResnetV1)** - Face-based detection
            - **EfficientNet-B0 + GRU** - Video content analysis
            - **Desklib AI Text Detector** - Text authenticity
            """)
        
        with col2:
            st.markdown("#### Frontend Technologies")
            st.markdown("""
            - **Streamlit** - Web application framework
            - **Plotly** - Interactive charts and graphs
            - **Pandas** - Data manipulation
            - **Requests** - API communication
            """)
            
            st.markdown("#### Deployment")
            st.markdown("""
            - **Streamlit Cloud** - Web hosting
            - **MongoDB Atlas** - Cloud database
            - **Ngrok** - API exposure
            """)
    
    with tab3:
        st.markdown("### GitHub Repository & Resources")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### Source Code")
            st.markdown("""
            **Main Repository:**
            [AI Detection Platform](https://github.com/your-username/ai-detection-platform)
            
            **Model Repository:**
            [AI Detection Models](https://github.com/your-username/ai-detection-models)
            """)
            
            st.markdown("#### Documentation")
            st.markdown("""
            - [API Documentation](https://your-docs-url.com)
            - [Model Training Guide](https://your-docs-url.com/training)
            - [Deployment Guide](https://your-docs-url.com/deployment)
            """)
        
        with col2:
            st.markdown("#### Contributing")
            st.markdown("""
            We welcome contributions! Please check out:
            - [Contributing Guidelines](https://github.com/your-username/ai-detection-platform/CONTRIBUTING.md)
            - [Code of Conduct](https://github.com/your-username/ai-detection-platform/CODE_OF_CONDUCT.md)
            - [Issue Tracker](https://github.com/your-username/ai-detection-platform/issues)
            """)
            
            st.markdown("#### Contact")
            st.markdown("""
            - **Email:** support@aidetection.com
            - **Discord:** [Join our community](https://discord.gg/aidetection)
            - **Twitter:** [@AIDetectionPlatform](https://twitter.com/aidetection)
            """)

def show_access_token_validation():
    """Show access token validation modal"""
    st.markdown('<div class="info-box">', unsafe_allow_html=True)
    st.markdown("### Access Token Required")
    st.markdown("Please enter your access token to use the AI detection models.")
    st.markdown('</div>', unsafe_allow_html=True)
    
    with st.form("token_validation"):
        access_token = st.text_input(
            "Access Token:",
            placeholder="Enter your 16-character access token",
            max_chars=16,
            help="You received this token when you signed up"
        )
        
        col1, col2 = st.columns([1, 1])
        with col1:
            validate_btn = st.form_submit_button("Validate Token", width="stretch")
        with col2:
            back_btn = st.form_submit_button("Back to Dashboard", width="stretch")
    
    # Handle form submissions outside the form
    if validate_btn:
        if access_token:
            # Use real token validation
            auth_manager = get_auth_manager()
            result = auth_manager.validate_access_token(st.session_state.user_email, access_token)
            
            if result["success"]:
                st.session_state.access_token_validated = True
                st.session_state.user_access_token = access_token
                st.success("Access token validated successfully!")
                st.rerun()
            else:
                st.error("You could not run the models, invalid access token")
        else:
            st.error("Please enter your access token")
    
    if back_btn:
        st.session_state.current_page = 'dashboard'
        st.rerun()

if __name__ == "__main__":
    main()