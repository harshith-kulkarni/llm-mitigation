"""
AI Detection Web Application
Main Streamlit Application Entry Point
"""

import streamlit as st
import sys
import os

# Add the current directory to Python path for imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Import database and auth components
from components.auth import get_auth_manager
from components.database import get_results_manager

# Page configuration
st.set_page_config(
    page_title="AI Detection Platform",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
        margin-bottom: 2rem;
    }
    .stButton > button {
        width: 100%;
        border-radius: 10px;
        height: 3em;
        font-weight: bold;
    }
    .success-box {
        padding: 1rem;
        border-radius: 10px;
        background-color: #d4edda;
        border: 1px solid #c3e6cb;
        color: #155724;
        margin: 1rem 0;
    }
    .error-box {
        padding: 1rem;
        border-radius: 10px;
        background-color: #f8d7da;
        border: 1px solid #f5c6cb;
        color: #721c24;
        margin: 1rem 0;
    }
    .info-box {
        padding: 1rem;
        border-radius: 10px;
        background-color: #d1ecf1;
        border: 1px solid #bee5eb;
        color: #0c5460;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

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

    # Sidebar navigation
    with st.sidebar:
        st.markdown("## 🤖 AI Detection Platform")
        
        if not st.session_state.authenticated:
            # Authentication pages
            page = st.selectbox(
                "Navigate to:",
                ["Login", "Sign Up"],
                key="auth_nav"
            )
            st.session_state.current_page = page.lower().replace(" ", "_")
        else:
            # Main application pages
            page = st.selectbox(
                "Navigate to:",
                ["Dashboard", "Run Models", "Links & Info"],
                key="main_nav"
            )
            st.session_state.current_page = page.lower().replace(" ", "_").replace("&", "and")
            
            # User info and logout
            st.markdown("---")
            st.markdown(f"**Logged in as:** {st.session_state.user_email}")
            if st.button("Logout", key="logout_btn"):
                # Clear session state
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
    st.markdown('<h1 class="main-header">🔐 Login to AI Detection Platform</h1>', unsafe_allow_html=True)
    
    with st.container():
        col1, col2, col3 = st.columns([1, 2, 1])
        
        with col2:
            with st.form("login_form"):
                st.markdown("### Enter your credentials")
                
                email = st.text_input("Email or Username", placeholder="Enter your email or username")
                password = st.text_input("Password", type="password", placeholder="Enter your password")
                
                login_btn = st.form_submit_button("Login", use_container_width=True)
                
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
    st.markdown('<h1 class="main-header">📝 Sign Up for AI Detection Platform</h1>', unsafe_allow_html=True)
    
    with st.container():
        col1, col2, col3 = st.columns([1, 2, 1])
        
        with col2:
            with st.form("signup_form"):
                st.markdown("### Create your account")
                
                name = st.text_input("Full Name", placeholder="Enter your full name")
                email = st.text_input("Email", placeholder="Enter your email address")
                password = st.text_input("Password", type="password", placeholder="Create a strong password")
                confirm_password = st.text_input("Confirm Password", type="password", placeholder="Confirm your password")
                
                signup_btn = st.form_submit_button("Create Account", use_container_width=True)
            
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
                st.markdown("### 🔑 Your Access Token")
                st.markdown("**Save this token safely! You'll need it to run AI models.**")
                st.code(st.session_state.generated_token, language=None)
                st.markdown("</div>", unsafe_allow_html=True)
                
                # Copy button outside the form
                col_a, col_b = st.columns([1, 1])
                with col_a:
                    if st.button("📋 Copy Access Token", key="copy_token"):
                        st.info("Access token copied to clipboard! (Feature to be implemented)")
                
                with col_b:
                    if st.button("✅ Continue to Login", key="goto_login"):
                        # Clear signup state and go to login
                        st.session_state.signup_success = False
                        st.session_state.current_page = 'login'
                        st.rerun()

def show_dashboard_page():
    """Display dashboard with analytics"""
    st.markdown('<h1 class="main-header">📊 Analytics Dashboard</h1>', unsafe_allow_html=True)
    
    # Check if user needs to validate access token
    if not st.session_state.access_token_validated:
        show_access_token_validation()
        return
    
    # Get real data from MongoDB
    results_manager = get_results_manager()
    analytics = results_manager.get_user_analytics(st.session_state.user_email)
    recent_detections = results_manager.get_recent_detections(st.session_state.user_email, limit=10)
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("### 📈 Detection Results Overview")
        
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
                        color_discrete_map={'AI Generated': '#ff6b6b', 'Human Made': '#4ecdc4'})
            
            fig.update_traces(textposition='inside', textinfo='percent+label')
            fig.update_layout(height=400)
            
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("📊 No detection data available yet. Start using the models to see your analytics!")
            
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
                        color_discrete_map={'No Data': '#cccccc'})
            
            fig.update_traces(textposition='inside', textinfo='label')
            fig.update_layout(height=400)
            
            st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        st.markdown("### 📋 Recent Detections")
        
        if recent_detections:
            # Convert to DataFrame for display
            import pandas as pd
            recent_df = pd.DataFrame(recent_detections)
            st.dataframe(recent_df, use_container_width=True)
        else:
            st.info("No recent detections found. Start analyzing content to see results here!")
        
        # Real statistics from database
        st.markdown("### 📊 Statistics")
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
    st.markdown('<h1 class="main-header">🤖 Run AI Detection Models</h1>', unsafe_allow_html=True)
    
    # Check if user needs to validate access token
    if not st.session_state.access_token_validated:
        show_access_token_validation()
        return
    
    # Model selection tabs
    tab1, tab2, tab3 = st.tabs(["📝 Text Detection", "🖼️ Image Detection", "🎥 Video Detection"])
    
    with tab1:
        st.markdown("### Analyze Text for AI Generation")
        
        text_input = st.text_area(
            "Enter text to analyze:",
            placeholder="Paste or type the text you want to analyze for AI generation...",
            height=200
        )
        
        col1, col2 = st.columns([3, 1])
        with col2:
            if st.button("🔍 Analyze Text", key="analyze_text", use_container_width=True):
                if text_input.strip():
                    with st.spinner("Analyzing text..."):
                        # TODO: Call actual API
                        # Placeholder result
                        st.success("Analysis Complete!")
                        
                        col_a, col_b = st.columns(2)
                        with col_a:
                            st.metric("Result", "AI Generated")
                        with col_b:
                            st.metric("Confidence", "98.2%")
                        
                        st.markdown("**Analysis Details:**")
                        st.info("This text shows patterns consistent with AI-generated content based on linguistic analysis.")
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
                st.image(uploaded_image, caption="Uploaded Image", use_column_width=True)
            
            with col2:
                if st.button("🔍 Analyze Image", key="analyze_image", use_container_width=True):
                    with st.spinner("Analyzing image..."):
                        # TODO: Call actual API
                        # Placeholder result
                        st.success("Analysis Complete!")
                        
                        st.metric("Result", "Human Made")
                        st.metric("Confidence", "76.5%")
                        st.metric("Fake Score", "8.3")
                        
                        st.markdown("**Analysis Details:**")
                        st.info("This image appears to be authentic based on facial feature analysis.")
    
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
                
                if st.button("🔍 Analyze Video", key="analyze_video", use_container_width=True):
                    with st.spinner("Analyzing video... This may take a few minutes."):
                        # TODO: Call actual API
                        # Placeholder result
                        st.success("Analysis Complete!")
                        
                        if detection_type == "Face-based Detection":
                            st.metric("Result", "AI Generated")
                            st.metric("Average Score", "12.7")
                            st.metric("Threshold", "10.0")
                        else:
                            st.metric("Result", "Human Made")
                            st.metric("Confidence", "89.1%")
                        
                        st.markdown("**Analysis Details:**")
                        st.info(f"Video analyzed using {detection_type.lower()} with high accuracy.")

def show_links_page():
    """Display links and information page"""
    st.markdown('<h1 class="main-header">🔗 Links & Information</h1>', unsafe_allow_html=True)
    
    tab1, tab2, tab3 = st.tabs(["📚 Model Usage", "🔧 Technology Stack", "🌐 GitHub & Resources"])
    
    with tab1:
        st.markdown("### 🤖 How to Use Our AI Detection Models")
        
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
        st.markdown("### 🛠️ Technology Stack")
        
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
        st.markdown("### 🌐 GitHub Repository & Resources")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.markdown("#### 📂 Source Code")
            st.markdown("""
            **Main Repository:**
            [🔗 AI Detection Platform](https://github.com/your-username/ai-detection-platform)
            
            **Model Repository:**
            [🔗 AI Detection Models](https://github.com/your-username/ai-detection-models)
            """)
            
            st.markdown("#### 📖 Documentation")
            st.markdown("""
            - [API Documentation](https://your-docs-url.com)
            - [Model Training Guide](https://your-docs-url.com/training)
            - [Deployment Guide](https://your-docs-url.com/deployment)
            """)
        
        with col2:
            st.markdown("#### 🤝 Contributing")
            st.markdown("""
            We welcome contributions! Please check out:
            - [Contributing Guidelines](https://github.com/your-username/ai-detection-platform/CONTRIBUTING.md)
            - [Code of Conduct](https://github.com/your-username/ai-detection-platform/CODE_OF_CONDUCT.md)
            - [Issue Tracker](https://github.com/your-username/ai-detection-platform/issues)
            """)
            
            st.markdown("#### 📧 Contact")
            st.markdown("""
            - **Email:** support@aidetection.com
            - **Discord:** [Join our community](https://discord.gg/aidetection)
            - **Twitter:** [@AIDetectionPlatform](https://twitter.com/aidetection)
            """)

def show_access_token_validation():
    """Show access token validation modal"""
    st.markdown('<div class="info-box">', unsafe_allow_html=True)
    st.markdown("### 🔑 Access Token Required")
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
            validate_btn = st.form_submit_button("Validate Token", use_container_width=True)
        with col2:
            back_btn = st.form_submit_button("Back to Dashboard", use_container_width=True)
    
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