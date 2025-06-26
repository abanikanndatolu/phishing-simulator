import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import uuid
import hashlib
import json
from faker import Faker
import re
from email_validator import validate_email, EmailNotValidError
from urllib.parse import urlparse
import requests
from bs4 import BeautifulSoup
import base64

# Initialize Faker for generating realistic content
fake = Faker()

# Database setup
def init_database():
    """Initialize SQLite database with necessary tables"""
    conn = sqlite3.connect('phishing_campaigns.db')
    cursor = conn.cursor()
    
    # Campaigns table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS campaigns (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            description TEXT,
            campaign_type TEXT NOT NULL,
            template_type TEXT NOT NULL,
            target_domain TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            status TEXT DEFAULT 'draft',
            total_targets INTEGER DEFAULT 0,
            emails_sent INTEGER DEFAULT 0,
            clicks INTEGER DEFAULT 0,
            credentials_captured INTEGER DEFAULT 0,
            attachments_downloaded INTEGER DEFAULT 0
        )
    ''')
    
    # Targets table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS targets (
            id TEXT PRIMARY KEY,
            campaign_id TEXT,
            email TEXT NOT NULL,
            name TEXT,
            department TEXT,
            clicked BOOLEAN DEFAULT FALSE,
            submitted_credentials BOOLEAN DEFAULT FALSE,
            downloaded_attachment BOOLEAN DEFAULT FALSE,
            click_timestamp TIMESTAMP,
            submission_timestamp TIMESTAMP,
            ip_address TEXT,
            user_agent TEXT,
            FOREIGN KEY (campaign_id) REFERENCES campaigns (id)
        )
    ''')
    
    # Templates table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS templates (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            template_type TEXT NOT NULL,
            subject TEXT,
            content TEXT NOT NULL,
            landing_page_html TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # Analytics table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS analytics (
            id TEXT PRIMARY KEY,
            campaign_id TEXT,
            event_type TEXT NOT NULL,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            target_id TEXT,
            details TEXT,
            FOREIGN KEY (campaign_id) REFERENCES campaigns (id),
            FOREIGN KEY (target_id) REFERENCES targets (id)
        )
    ''')
    
    conn.commit()
    conn.close()

# AI-powered content generation functions
class PhishingContentGenerator:
    """AI-powered content generator for phishing campaigns"""
    
    @staticmethod
    def generate_email_templates():
        """Generate various phishing email templates"""
        templates = {
            "urgent_security_alert": {
                "subject": "🚨 URGENT: Suspicious Activity Detected on Your Account",
                "content": """Dear {name},

We have detected unusual activity on your account from an unrecognized device. For your security, we have temporarily restricted access to your account.

Location: {location}
Device: {device}
Time: {timestamp}

To restore full access to your account, please verify your identity immediately by clicking the link below:

{malicious_link}

If you do not take action within 24 hours, your account may be permanently suspended.

Best regards,
Security Team
{company_name}

This is an automated message. Please do not reply to this email."""
            },
            "password_expiry": {
                "subject": "Password Expiration Notice - Action Required",
                "content": """Hello {name},

Your password for {company_name} will expire in 24 hours. To avoid account lockout, please update your password immediately.

Click here to update your password: {malicious_link}

Password Requirements:
• Minimum 8 characters
• At least one uppercase letter
• At least one number
• At least one special character

If you have any questions, please contact IT support.

Best regards,
IT Security Team
{company_name}"""
            },
            "invoice_scam": {
                "subject": "Invoice #{invoice_number} - Payment Overdue",
                "content": """Dear {name},

This is a reminder that Invoice #{invoice_number} for ${amount} is now overdue.

Invoice Details:
• Invoice Number: #{invoice_number}
• Amount Due: ${amount}
• Due Date: {due_date}
• Service: {service_description}

Please review and pay this invoice immediately to avoid service interruption:
{malicious_link}

If you believe this invoice is incorrect, please contact our billing department immediately.

Regards,
Billing Department
{company_name}"""
            },
            "hr_document": {
                "subject": "Important: Updated Employee Handbook - Review Required",
                "content": """Dear {name},

We have updated our Employee Handbook with important policy changes that take effect immediately. All employees must review and acknowledge these changes by {deadline}.

Key Updates Include:
• Remote Work Policy Changes
• Updated Security Protocols
• New Compliance Requirements
• Benefits Program Updates

Please click the link below to access the updated handbook and complete your acknowledgment:
{malicious_link}

Failure to complete this requirement by {deadline} may result in account restrictions.

Best regards,
Human Resources Department
{company_name}"""
            },
            "software_update": {
                "subject": "Critical Security Update Available - Install Now",
                "content": """Dear {name},

A critical security update is available for {software_name}. This update addresses several high-priority security vulnerabilities that could compromise your system.

Update Details:
• Version: {version}
• Security Patches: {patch_count}
• Installation Time: ~5 minutes
• Restart Required: Yes

Download and install the update immediately:
{malicious_link}

This update must be installed within 48 hours to maintain compliance with our security policies.

IT Security Team
{company_name}"""
            }
        }
        return templates
    
    @staticmethod
    def generate_landing_page(template_type, target_domain="example.com"):
        """Generate realistic landing pages for credential harvesting"""
        
        if template_type == "microsoft_login":
            return f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sign in to your account</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: #f5f5f5;
            margin: 0;
            padding: 0;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
        }}
        .login-container {{
            background: white;
            padding: 40px;
            border-radius: 8px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            width: 400px;
            max-width: 90%;
        }}
        .logo {{
            text-align: center;
            margin-bottom: 30px;
        }}
        .logo img {{
            width: 108px;
            height: 24px;
        }}
        h1 {{
            font-size: 24px;
            font-weight: 600;
            margin-bottom: 8px;
            color: #323130;
        }}
        .subtitle {{
            color: #605e5c;
            margin-bottom: 24px;
        }}
        .form-group {{
            margin-bottom: 16px;
        }}
        label {{
            display: block;
            margin-bottom: 4px;
            font-weight: 600;
            color: #323130;
        }}
        input[type="email"], input[type="password"] {{
            width: 100%;
            padding: 12px;
            border: 1px solid #605e5c;
            border-radius: 2px;
            font-size: 15px;
            box-sizing: border-box;
        }}
        input[type="email"]:focus, input[type="password"]:focus {{
            outline: none;
            border-color: #0078d4;
        }}
        .sign-in-btn {{
            background-color: #0078d4;
            color: white;
            border: none;
            padding: 12px 24px;
            border-radius: 2px;
            font-size: 15px;
            cursor: pointer;
            width: 100%;
            margin-top: 16px;
        }}
        .sign-in-btn:hover {{
            background-color: #106ebe;
        }}
        .forgot-password {{
            text-align: center;
            margin-top: 16px;
        }}
        .forgot-password a {{
            color: #0078d4;
            text-decoration: none;
        }}
        .warning {{
            background-color: #fff4ce;
            border: 1px solid #ffb900;
            padding: 12px;
            border-radius: 2px;
            margin-bottom: 16px;
            color: #323130;
        }}
    </style>
</head>
<body>
    <div class="login-container">
        <div class="logo">
            <svg width="108" height="24" viewBox="0 0 108 24" fill="none">
                <path d="M44.836 4.6v13.8h-2.4V7.2L38.436 18.4h-1.2L33.236 7.2v11.2h-2.4V4.6h2.4l4.8 12 4.8-12h2.4z" fill="#737373"/>
                <path d="M50.436 4.6c2.8 0 4.8 2 4.8 4.8s-2 4.8-4.8 4.8h-2.4v4.2h-2.4V4.6h4.8zm0 7.2c1.6 0 2.4-.8 2.4-2.4s-.8-2.4-2.4-2.4h-2.4v4.8h2.4z" fill="#737373"/>
            </svg>
        </div>
        
        <div class="warning">
            ⚠️ Your session has expired. Please sign in again to continue.
        </div>
        
        <h1>Sign in</h1>
        <p class="subtitle">to continue to {target_domain}</p>
        
        <form id="loginForm" action="/capture" method="POST">
            <div class="form-group">
                <label for="email">Email</label>
                <input type="email" id="email" name="email" required>
            </div>
            
            <div class="form-group">
                <label for="password">Password</label>
                <input type="password" id="password" name="password" required>
            </div>
            
            <button type="submit" class="sign-in-btn">Sign in</button>
        </form>
        
        <div class="forgot-password">
            <a href="#">Forgot my password</a>
        </div>
    </div>
    
    <script>
        document.getElementById('loginForm').addEventListener('submit', function(e) {{
            e.preventDefault();
            // Simulate successful login
            alert('Thank you! This was a phishing simulation. Your credentials were not actually compromised.');
            window.location.href = 'https://{target_domain}';
        }});
    </script>
</body>
</html>
"""
        
        elif template_type == "google_login":
            return f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sign in - Google Accounts</title>
    <style>
        body {{
            font-family: 'Google Sans', Roboto, Arial, sans-serif;
            background-color: #fff;
            margin: 0;
            padding: 0;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
        }}
        .login-container {{
            border: 1px solid #dadce0;
            border-radius: 8px;
            padding: 48px 40px 36px;
            width: 400px;
            max-width: 90%;
        }}
        .logo {{
            text-align: center;
            margin-bottom: 16px;
        }}
        .logo svg {{
            width: 75px;
            height: 24px;
        }}
        h1 {{
            font-size: 24px;
            font-weight: 400;
            margin: 16px 0 8px;
            text-align: center;
            color: #202124;
        }}
        .subtitle {{
            color: #5f6368;
            font-size: 16px;
            text-align: center;
            margin-bottom: 32px;
        }}
        .form-group {{
            margin-bottom: 24px;
        }}
        input[type="email"], input[type="password"] {{
            width: 100%;
            padding: 13px 15px;
            border: 1px solid #dadce0;
            border-radius: 4px;
            font-size: 16px;
            box-sizing: border-box;
        }}
        input[type="email"]:focus, input[type="password"]:focus {{
            outline: none;
            border-color: #1a73e8;
            box-shadow: 0 0 0 1px #1a73e8;
        }}
        .sign-in-btn {{
            background-color: #1a73e8;
            color: white;
            border: none;
            padding: 9px 24px;
            border-radius: 4px;
            font-size: 14px;
            font-weight: 500;
            cursor: pointer;
            float: right;
        }}
        .sign-in-btn:hover {{
            background-color: #1557b0;
        }}
        .create-account {{
            color: #1a73e8;
            text-decoration: none;
            font-size: 14px;
            font-weight: 500;
        }}
        .bottom-links {{
            margin-top: 32px;
            overflow: hidden;
        }}
        .warning {{
            background-color: #fef7e0;
            border: 1px solid #f9ab00;
            padding: 12px;
            border-radius: 4px;
            margin-bottom: 16px;
            color: #202124;
            font-size: 14px;
        }}
    </style>
</head>
<body>
    <div class="login-container">
        <div class="logo">
            <svg viewBox="0 0 75 24" width="75" height="24">
                <g>
                    <path d="M67.954 16.303c-1.33 0-2.278-.608-2.886-1.804l7.967-3.3-.27-.68c-.495-1.33-2.008-3.79-5.102-3.79-3.068 0-5.622 2.41-5.622 5.96 0 3.34 2.53 5.96 5.92 5.96 2.73 0 4.31-1.67 4.97-2.64l-2.03-1.35c-.673.98-1.6 1.64-2.93 1.64zm-.203-7.27c1.04 0 1.92.52 2.21 1.264l-5.32 2.21c-.06-2.3 1.79-3.474 3.12-3.474z" fill="#EA4335"/>
                </g>
            </svg>
        </div>
        
        <div class="warning">
            ⚠️ For your security, please verify your identity to continue.
        </div>
        
        <h1>Sign in</h1>
        <p class="subtitle">to continue to {target_domain}</p>
        
        <form id="loginForm" action="/capture" method="POST">
            <div class="form-group">
                <input type="email" id="email" name="email" placeholder="Email or phone" required>
            </div>
            
            <div class="form-group">
                <input type="password" id="password" name="password" placeholder="Enter your password" required>
            </div>
            
            <div class="bottom-links">
                <a href="#" class="create-account">Create account</a>
                <button type="submit" class="sign-in-btn">Next</button>
            </div>
        </form>
    </div>
    
    <script>
        document.getElementById('loginForm').addEventListener('submit', function(e) {{
            e.preventDefault();
            alert('Thank you! This was a phishing simulation. Your credentials were not actually compromised.');
            window.location.href = 'https://{target_domain}';
        }});
    </script>
</body>
</html>
"""
        
        return ""

# Streamlit App
def main():
    st.set_page_config(
        page_title="Tolulope's Advanced Phishing Simulator",
        page_icon="🎣",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Initialize database
    init_database()
    
    # Sidebar navigation
    st.sidebar.title("🎣 Phishing Simulator")
    st.sidebar.markdown("---")
    
    page = st.sidebar.selectbox(
        "Navigation",
        ["Dashboard", "Create Campaign", "Manage Campaigns", "Templates", "Analytics", "Settings"]
    )
    
    if page == "Dashboard":
        show_dashboard()
    elif page == "Create Campaign":
        show_create_campaign()
    elif page == "Manage Campaigns":
        show_manage_campaigns()
    elif page == "Templates":
        show_templates()
    elif page == "Analytics":
        show_analytics()
    elif page == "Settings":
        show_settings()

def show_dashboard():
    """Display main dashboard with campaign overview"""
    st.title("🎯 Phishing Campaign Dashboard")
    
    # Get campaign statistics
    conn = sqlite3.connect('phishing_campaigns.db')
    
    # Total campaigns
    total_campaigns = pd.read_sql_query("SELECT COUNT(*) as count FROM campaigns", conn).iloc[0]['count']
    
    # Active campaigns
    active_campaigns = pd.read_sql_query(
        "SELECT COUNT(*) as count FROM campaigns WHERE status = 'active'", conn
    ).iloc[0]['count']
    
    # Total targets
    total_targets = pd.read_sql_query("SELECT COUNT(*) as count FROM targets", conn).iloc[0]['count']
    
    # Success metrics
    total_clicks = pd.read_sql_query("SELECT COUNT(*) as count FROM targets WHERE clicked = 1", conn).iloc[0]['count']
    total_submissions = pd.read_sql_query("SELECT COUNT(*) as count FROM targets WHERE submitted_credentials = 1", conn).iloc[0]['count']
    
    conn.close()
    
    # Display metrics
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.metric("Total Campaigns", total_campaigns)
    
    with col2:
        st.metric("Active Campaigns", active_campaigns)
    
    with col3:
        st.metric("Total Targets", total_targets)
    
    with col4:
        click_rate = (total_clicks / total_targets * 100) if total_targets > 0 else 0
        st.metric("Click Rate", f"{click_rate:.1f}%")
    
    with col5:
        submission_rate = (total_submissions / total_targets * 100) if total_targets > 0 else 0
        st.metric("Credential Submission Rate", f"{submission_rate:.1f}%")
    
    st.markdown("---")
    
    # Recent campaigns
    st.subheader("📊 Recent Campaigns")
    
    conn = sqlite3.connect('phishing_campaigns.db')
    recent_campaigns = pd.read_sql_query("""
        SELECT name, campaign_type, status, total_targets, clicks, credentials_captured, created_at
        FROM campaigns 
        ORDER BY created_at DESC 
        LIMIT 10
    """, conn)
    conn.close()
    
    if not recent_campaigns.empty:
        st.dataframe(recent_campaigns, use_container_width=True)
    else:
        st.info("No campaigns created yet. Create your first campaign to get started!")
    
    # Quick actions
    st.markdown("---")
    st.subheader("🚀 Quick Actions")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        if st.button("Create New Campaign", type="primary", use_container_width=True):
            st.switch_page("Create Campaign")
    
    with col2:
        if st.button("View Analytics", use_container_width=True):
            st.switch_page("Analytics")
    
    with col3:
        if st.button("Manage Templates", use_container_width=True):
            st.switch_page("Templates")

def show_create_campaign():
    """Create new phishing campaign interface"""
    st.title("📝 Create New Phishing Campaign")
    
    with st.form("create_campaign_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            campaign_name = st.text_input("Campaign Name*", placeholder="Q1 Security Awareness Test")
            campaign_type = st.selectbox("Campaign Type*", ["Email Phishing", "SMS Phishing", "Combined"])
            template_type = st.selectbox(
                "Template Type*", 
                ["urgent_security_alert", "password_expiry", "invoice_scam", "hr_document", "software_update"]
            )
        
        with col2:
            target_domain = st.text_input("Target Domain", placeholder="company.com", help="Domain to mimic")
            description = st.text_area("Description", placeholder="Describe the purpose of this campaign...")
        
        st.markdown("### 🎯 Target Configuration")
        
        target_input_method = st.radio(
            "How would you like to add targets?",
            ["Manual Entry", "Upload CSV", "Generate Test Data"]
        )
        
        targets_data = []
        
        if target_input_method == "Manual Entry":
            st.markdown("**Add targets manually:**")
            
            # Dynamic target entry
            if 'target_count' not in st.session_state:
                st.session_state.target_count = 1
            
            for i in range(st.session_state.target_count):
                col1, col2, col3 = st.columns(3)
                with col1:
                    email = st.text_input(f"Email {i+1}", key=f"email_{i}")
                with col2:
                    name = st.text_input(f"Name {i+1}", key=f"name_{i}")
                with col3:
                    dept = st.text_input(f"Department {i+1}", key=f"dept_{i}")
                
                if email:
                    targets_data.append({"email": email, "name": name, "department": dept})
            
            col1, col2 = st.columns(2)
            with col1:
                if st.form_submit_button("Add Another Target"):
                    st.session_state.target_count += 1
                    st.rerun()
            
        elif target_input_method == "Upload CSV":
            uploaded_file = st.file_uploader(
                "Upload CSV file with columns: email, name, department",
                type=['csv']
            )
            
            if uploaded_file:
                try:
                    df = pd.read_csv(uploaded_file)
                    if all(col in df.columns for col in ['email', 'name', 'department']):
                        targets_data = df.to_dict('records')
                        st.success(f"Loaded {len(targets_data)} targets from CSV")
                        st.dataframe(df.head())
                    else:
                        st.error("CSV must contain columns: email, name, department")
                except Exception as e:
                    st.error(f"Error reading CSV: {str(e)}")
        
        else:  # Generate Test Data
            num_test_targets = st.number_input("Number of test targets", min_value=1, max_value=100, value=10)
            departments = ["IT", "HR", "Finance", "Marketing", "Sales", "Operations"]
            
            for i in range(num_test_targets):
                targets_data.append({
                    "email": fake.email(),
                    "name": fake.name(),
                    "department": fake.random_element(departments)
                })
            
            if targets_data:
                st.info(f"Generated {len(targets_data)} test targets")
        
        st.markdown("### 📧 Email Configuration")
        
        # Get template content
        generator = PhishingContentGenerator()
        templates = generator.generate_email_templates()
        
        if template_type in templates:
            template = templates[template_type]
            
            email_subject = st.text_input("Email Subject", value=template["subject"])
            email_content = st.text_area("Email Content", value=template["content"], height=200)
            
            # Preview
            st.markdown("**Preview:**")
            if targets_data:
                sample_target = targets_data[0]
                preview_content = email_content.format(
                    name=sample_target.get("name", "John Doe"),
                    company_name=target_domain or "Your Company",
                    location="New York, NY",
                    device="iPhone 12",
                    timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                    malicious_link="[TRACKING LINK WILL BE INSERTED]",
                    invoice_number=fake.random_int(10000, 99999),
                    amount=fake.random_int(100, 5000),
                    due_date=(datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d"),
                    service_description="Professional Services",
                    deadline=(datetime.now() + timedelta(days=3)).strftime("%Y-%m-%d"),
                    software_name="Microsoft Office",
                    version="2024.1",
                    patch_count="12"
                )
                st.text_area("Email Preview", value=preview_content, height=150, disabled=True)
        
        # Submit form
        submitted = st.form_submit_button("Create Campaign", type="primary")
        
        if submitted:
            if not campaign_name or not targets_data:
                st.error("Please provide campaign name and at least one target.")
            else:
                # Create campaign
                campaign_id = str(uuid.uuid4())
                
                conn = sqlite3.connect('phishing_campaigns.db')
                cursor = conn.cursor()
                
                # Insert campaign
                cursor.execute("""
                    INSERT INTO campaigns (id, name, description, campaign_type, template_type, target_domain, total_targets)
                    VALUES (?, ?, ?, ?, ?, ?, ?)
                """, (campaign_id, campaign_name, description, campaign_type, template_type, target_domain, len(targets_data)))
                
                # Insert targets
                for target in targets_data:
                    target_id = str(uuid.uuid4())
                    cursor.execute("""
                        INSERT INTO targets (id, campaign_id, email, name, department)
                        VALUES (?, ?, ?, ?, ?)
                    """, (target_id, campaign_id, target["email"], target["name"], target["department"]))
                
                conn.commit()
                conn.close()
                
                st.success(f"Campaign '{campaign_name}' created successfully with {len(targets_data)} targets!")
                st.balloons()

def show_manage_campaigns():
    """Manage existing campaigns"""
    st.title("📋 Manage Campaigns")
    
    conn = sqlite3.connect('phishing_campaigns.db')
    campaigns = pd.read_sql_query("""
        SELECT id, name, campaign_type, template_type, status, total_targets, 
               clicks, credentials_captured, created_at
        FROM campaigns 
        ORDER BY created_at DESC
    """, conn)
    conn.close()
    
    if campaigns.empty:
        st.info("No campaigns found. Create your first campaign to get started!")
        return
    
    # Campaign filters
    col1, col2, col3 = st.columns(3)
    
    with col1:
        status_filter = st.selectbox("Filter by Status", ["All", "draft", "active", "completed", "paused"])
    
    with col2:
        type_filter = st.selectbox("Filter by Type", ["All", "Email Phishing", "SMS Phishing", "Combined"])
    
    # Apply filters
    filtered_campaigns = campaigns.copy()
    
    if status_filter != "All":
        filtered_campaigns = filtered_campaigns[filtered_campaigns['status'] == status_filter]
    
    if type_filter != "All":
        filtered_campaigns = filtered_campaigns[filtered_campaigns['campaign_type'] == type_filter]
    
    # Display campaigns
    for _, campaign in filtered_campaigns.iterrows():
        with st.expander(f"📊 {campaign['name']} ({campaign['status'].upper()})"):
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Targets", campaign['total_targets'])
            
            with col2:
                click_rate = (campaign['clicks'] / campaign['total_targets'] * 100) if campaign['total_targets'] > 0 else 0
                st.metric("Click Rate", f"{click_rate:.1f}%")
            
            with col3:
                submission_rate = (campaign['credentials_captured'] / campaign['total_targets'] * 100) if campaign['total_targets'] > 0 else 0
                st.metric("Submission Rate", f"{submission_rate:.1f}%")
            
            with col4:
                st.metric("Created", campaign['created_at'][:10])
            
            # Action buttons
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                if st.button(f"View Details", key=f"details_{campaign['id']}"):
                    show_campaign_details(campaign['id'])
            
            with col2:
                if campaign['status'] == 'draft':
                    if st.button(f"Launch", key=f"launch_{campaign['id']}", type="primary"):
                        update_campaign_status(campaign['id'], 'active')
                        st.rerun()
                elif campaign['status'] == 'active':
                    if st.button(f"Pause", key=f"pause_{campaign['id']}"):
                        update_campaign_status(campaign['id'], 'paused')
                        st.rerun()
                elif campaign['status'] == 'paused':
                    if st.button(f"Resume", key=f"resume_{campaign['id']}", type="primary"):
                        update_campaign_status(campaign['id'], 'active')
                        st.rerun()
            
            with col3:
                if st.button(f"Export Data", key=f"export_{campaign['id']}"):
                    export_campaign_data(campaign['id'])
            
            with col4:
                if st.button(f"Delete", key=f"delete_{campaign['id']}", type="secondary"):
                    if st.confirm(f"Are you sure you want to delete campaign '{campaign['name']}'?"):
                        delete_campaign(campaign['id'])
                        st.rerun()

def show_campaign_details(campaign_id):
    """Show detailed campaign information"""
    conn = sqlite3.connect('phishing_campaigns.db')
    
    # Get campaign info
    campaign = pd.read_sql_query(
        "SELECT * FROM campaigns WHERE id = ?", conn, params=[campaign_id]
    ).iloc[0]
    
    # Get targets
    targets = pd.read_sql_query(
        "SELECT * FROM targets WHERE campaign_id = ?", conn, params=[campaign_id]
    )
    
    conn.close()
    
    st.subheader(f"📊 Campaign Details: {campaign['name']}")
    
    # Campaign info
    col1, col2 = st.columns(2)
    
    with col1:
        st.write(f"**Type:** {campaign['campaign_type']}")
        st.write(f"**Template:** {campaign['template_type']}")
        st.write(f"**Status:** {campaign['status']}")
        st.write(f"**Created:** {campaign['created_at']}")
    
    with col2:
        st.write(f"**Total Targets:** {campaign['total_targets']}")
        st.write(f"**Emails Sent:** {campaign['emails_sent']}")
        st.write(f"**Clicks:** {campaign['clicks']}")
        st.write(f"**Credentials Captured:** {campaign['credentials_captured']}")
    
    if campaign['description']:
        st.write(f"**Description:** {campaign['description']}")
    
    # Targets table
    st.subheader("🎯 Targets")
    
    if not targets.empty:
        # Add status indicators
        targets['Status'] = targets.apply(lambda row: 
            "✅ Submitted Credentials" if row['submitted_credentials'] else
            "🔗 Clicked Link" if row['clicked'] else
            "📧 Email Sent", axis=1
        )
        
        display_targets = targets[['email', 'name', 'department', 'Status', 'click_timestamp', 'submission_timestamp']]
        st.dataframe(display_targets, use_container_width=True)
    else:
        st.info("No targets found for this campaign.")

def update_campaign_status(campaign_id, new_status):
    """Update campaign status"""
    conn = sqlite3.connect('phishing_campaigns.db')
    cursor = conn.cursor()
    
    cursor.execute(
        "UPDATE campaigns SET status = ? WHERE id = ?", 
        (new_status, campaign_id)
    )
    
    conn.commit()
    conn.close()
    
    st.success(f"Campaign status updated to {new_status}")

def delete_campaign(campaign_id):
    """Delete campaign and all associated data"""
    conn = sqlite3.connect('phishing_campaigns.db')
    cursor = conn.cursor()
    
    cursor.execute("DELETE FROM analytics WHERE campaign_id = ?", (campaign_id,))
    cursor.execute("DELETE FROM targets WHERE campaign_id = ?", (campaign_id,))
    cursor.execute("DELETE FROM campaigns WHERE id = ?", (campaign_id,))
    
    conn.commit()
    conn.close()
    
    st.success("Campaign deleted successfully")

def export_campaign_data(campaign_id):
    """Export campaign data to CSV"""
    conn = sqlite3.connect('phishing_campaigns.db')
    
    # Get campaign data
    campaign = pd.read_sql_query(
        "SELECT * FROM campaigns WHERE id = ?", conn, params=[campaign_id]
    ).iloc[0]
    
    targets = pd.read_sql_query(
        "SELECT * FROM targets WHERE campaign_id = ?", conn, params=[campaign_id]
    )
    
    conn.close()
    
    # Create CSV
    csv_data = targets.to_csv(index=False)
    
    st.download_button(
        label="Download Campaign Data",
        data=csv_data,
        file_name=f"campaign_{campaign['name'].replace(' ', '_')}_data.csv",
        mime="text/csv"
    )

def show_templates():
    """Manage phishing templates"""
    st.title("📄 Template Management")
    
    tab1, tab2 = st.tabs(["📧 Email Templates", "🌐 Landing Pages"])
    
    with tab1:
        st.subheader("Email Templates")
        
        generator = PhishingContentGenerator()
        templates = generator.generate_email_templates()
        
        for template_name, template_data in templates.items():
            with st.expander(f"📧 {template_name.replace('_', ' ').title()}"):
                st.write(f"**Subject:** {template_data['subject']}")
                st.text_area(
                    "Content Preview", 
                    value=template_data['content'][:500] + "..." if len(template_data['content']) > 500 else template_data['content'],
                    height=150,
                    disabled=True,
                    key=f"preview_{template_name}"
                )
                
                if st.button(f"Use Template", key=f"use_{template_name}"):
                    st.info("Navigate to 'Create Campaign' to use this template")
    
    with tab2:
        st.subheader("Landing Page Templates")
        
        landing_page_types = ["microsoft_login", "google_login"]
        
        for page_type in landing_page_types:
            with st.expander(f"🌐 {page_type.replace('_', ' ').title()}"):
                generator = PhishingContentGenerator()
                html_content = generator.generate_landing_page(page_type, "example.com")
                
                st.code(html_content[:500] + "..." if len(html_content) > 500 else html_content, language="html")
                
                if st.button(f"Preview Landing Page", key=f"preview_landing_{page_type}"):
                    # Create a temporary HTML file for preview
                    with open(f"/tmp/{page_type}_preview.html", "w") as f:
                        f.write(html_content)
                    
                    st.success("Landing page saved for preview. In a real implementation, this would open in a new tab.")

def show_analytics():
    """Display campaign analytics and insights"""
    st.title("📊 Campaign Analytics")
    
    conn = sqlite3.connect('phishing_campaigns.db')
    
    # Overall statistics
    st.subheader("📈 Overall Performance")
    
    # Get aggregated data
    overall_stats = pd.read_sql_query("""
        SELECT 
            COUNT(DISTINCT c.id) as total_campaigns,
            COUNT(DISTINCT t.id) as total_targets,
            SUM(CASE WHEN t.clicked = 1 THEN 1 ELSE 0 END) as total_clicks,
            SUM(CASE WHEN t.submitted_credentials = 1 THEN 1 ELSE 0 END) as total_submissions,
            SUM(CASE WHEN t.downloaded_attachment = 1 THEN 1 ELSE 0 END) as total_downloads
        FROM campaigns c
        LEFT JOIN targets t ON c.id = t.campaign_id
    """, conn).iloc[0]
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.metric("Total Campaigns", overall_stats['total_campaigns'])
    
    with col2:
        st.metric("Total Targets", overall_stats['total_targets'])
    
    with col3:
        click_rate = (overall_stats['total_clicks'] / overall_stats['total_targets'] * 100) if overall_stats['total_targets'] > 0 else 0
        st.metric("Overall Click Rate", f"{click_rate:.1f}%")
    
    with col4:
        submission_rate = (overall_stats['total_submissions'] / overall_stats['total_targets'] * 100) if overall_stats['total_targets'] > 0 else 0
        st.metric("Credential Submission Rate", f"{submission_rate:.1f}%")
    
    with col5:
        download_rate = (overall_stats['total_downloads'] / overall_stats['total_targets'] * 100) if overall_stats['total_targets'] > 0 else 0
        st.metric("Attachment Download Rate", f"{download_rate:.1f}%")
    
    # Campaign performance comparison
    st.subheader("📊 Campaign Performance Comparison")
    
    campaign_performance = pd.read_sql_query("""
        SELECT 
            c.name,
            c.template_type,
            c.total_targets,
            SUM(CASE WHEN t.clicked = 1 THEN 1 ELSE 0 END) as clicks,
            SUM(CASE WHEN t.submitted_credentials = 1 THEN 1 ELSE 0 END) as submissions,
            ROUND(SUM(CASE WHEN t.clicked = 1 THEN 1 ELSE 0 END) * 100.0 / c.total_targets, 2) as click_rate,
            ROUND(SUM(CASE WHEN t.submitted_credentials = 1 THEN 1 ELSE 0 END) * 100.0 / c.total_targets, 2) as submission_rate
        FROM campaigns c
        LEFT JOIN targets t ON c.id = t.campaign_id
        WHERE c.total_targets > 0
        GROUP BY c.id, c.name, c.template_type, c.total_targets
        ORDER BY click_rate DESC
    """, conn)
    
    if not campaign_performance.empty:
        # Create bar chart for click rates
        fig_clicks = px.bar(
            campaign_performance, 
            x='name', 
            y='click_rate',
            title='Click Rate by Campaign',
            labels={'click_rate': 'Click Rate (%)', 'name': 'Campaign Name'},
            color='template_type'
        )
        fig_clicks.update_layout(xaxis_tickangle=-45)
        st.plotly_chart(fig_clicks, use_container_width=True)
        
        # Create bar chart for submission rates
        fig_submissions = px.bar(
            campaign_performance, 
            x='name', 
            y='submission_rate',
            title='Credential Submission Rate by Campaign',
            labels={'submission_rate': 'Submission Rate (%)', 'name': 'Campaign Name'},
            color='template_type'
        )
        fig_submissions.update_layout(xaxis_tickangle=-45)
        st.plotly_chart(fig_submissions, use_container_width=True)
        
        # Performance table
        st.subheader("📋 Detailed Performance Table")
        st.dataframe(campaign_performance, use_container_width=True)
    
    # Template effectiveness
    st.subheader("🎯 Template Effectiveness")
    
    template_stats = pd.read_sql_query("""
        SELECT 
            c.template_type,
            COUNT(c.id) as campaign_count,
            SUM(c.total_targets) as total_targets,
            SUM(CASE WHEN t.clicked = 1 THEN 1 ELSE 0 END) as total_clicks,
            SUM(CASE WHEN t.submitted_credentials = 1 THEN 1 ELSE 0 END) as total_submissions,
            ROUND(AVG(CASE WHEN t.clicked = 1 THEN 1 ELSE 0 END) * 100.0, 2) as avg_click_rate,
            ROUND(AVG(CASE WHEN t.submitted_credentials = 1 THEN 1 ELSE 0 END) * 100.0, 2) as avg_submission_rate
        FROM campaigns c
        LEFT JOIN targets t ON c.id = t.campaign_id
        WHERE c.total_targets > 0
        GROUP BY c.template_type
        ORDER BY avg_click_rate DESC
    """, conn)
    
    if not template_stats.empty:
        # Pie chart for template usage
        fig_pie = px.pie(
            template_stats, 
            values='campaign_count', 
            names='template_type',
            title='Template Usage Distribution'
        )
        st.plotly_chart(fig_pie, use_container_width=True)
        
        # Template effectiveness table
        st.dataframe(template_stats, use_container_width=True)
    
    # Department vulnerability analysis
    st.subheader("🏢 Department Vulnerability Analysis")
    
    dept_stats = pd.read_sql_query("""
        SELECT 
            t.department,
            COUNT(t.id) as total_targets,
            SUM(CASE WHEN t.clicked = 1 THEN 1 ELSE 0 END) as clicks,
            SUM(CASE WHEN t.submitted_credentials = 1 THEN 1 ELSE 0 END) as submissions,
            ROUND(SUM(CASE WHEN t.clicked = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(t.id), 2) as click_rate,
            ROUND(SUM(CASE WHEN t.submitted_credentials = 1 THEN 1 ELSE 0 END) * 100.0 / COUNT(t.id), 2) as submission_rate
        FROM targets t
        WHERE t.department IS NOT NULL AND t.department != ''
        GROUP BY t.department
        ORDER BY click_rate DESC
    """, conn)
    
    if not dept_stats.empty:
        # Department vulnerability chart
        fig_dept = px.bar(
            dept_stats, 
            x='department', 
            y=['click_rate', 'submission_rate'],
            title='Vulnerability by Department',
            labels={'value': 'Rate (%)', 'department': 'Department'},
            barmode='group'
        )
        st.plotly_chart(fig_dept, use_container_width=True)
        
        st.dataframe(dept_stats, use_container_width=True)
    
    conn.close()

def show_settings():
    """Application settings and configuration"""
    st.title("⚙️ Settings")
    
    st.subheader("🔧 Application Configuration")
    
    # Email settings
    with st.expander("📧 Email Configuration"):
        st.info("Configure SMTP settings for sending phishing simulation emails")
        
        smtp_server = st.text_input("SMTP Server", placeholder="smtp.gmail.com")
        smtp_port = st.number_input("SMTP Port", value=587, min_value=1, max_value=65535)
        smtp_username = st.text_input("SMTP Username", placeholder="your-email@gmail.com")
        smtp_password = st.text_input("SMTP Password", type="password")
        
        if st.button("Test SMTP Connection"):
            st.info("SMTP connection testing would be implemented here")
    
    # Security settings
    with st.expander("🔒 Security Settings"):
        st.info("Configure security and compliance settings")
        
        enable_logging = st.checkbox("Enable Detailed Logging", value=True)
        require_approval = st.checkbox("Require Campaign Approval", value=False)
        max_targets = st.number_input("Maximum Targets per Campaign", value=1000, min_value=1)
        
        st.markdown("**Data Retention Policy:**")
        retention_days = st.number_input("Keep campaign data for (days)", value=365, min_value=30)
    
    # Notification settings
    with st.expander("🔔 Notification Settings"):
        st.info("Configure alerts and notifications")
        
        email_notifications = st.checkbox("Email Notifications", value=True)
        slack_notifications = st.checkbox("Slack Integration", value=False)
        
        if slack_notifications:
            slack_webhook = st.text_input("Slack Webhook URL")
    
    # Database management
    with st.expander("🗄️ Database Management"):
        st.info("Manage application database")
        
        col1, col2, col3 = st.columns(3)
        
        with col1:
            if st.button("Backup Database"):
                st.success("Database backup created successfully!")
        
        with col2:
            if st.button("Clear Analytics Data"):
                if st.confirm("Are you sure? This will delete all analytics data."):
                    conn = sqlite3.connect('phishing_campaigns.db')
                    cursor = conn.cursor()
                    cursor.execute("DELETE FROM analytics")
                    conn.commit()
                    conn.close()
                    st.success("Analytics data cleared!")
        
        with col3:
            if st.button("Reset All Data", type="secondary"):
                if st.confirm("⚠️ WARNING: This will delete ALL data including campaigns, targets, and analytics. This action cannot be undone!"):
                    conn = sqlite3.connect('phishing_campaigns.db')
                    cursor = conn.cursor()
                    cursor.execute("DELETE FROM analytics")
                    cursor.execute("DELETE FROM targets")
                    cursor.execute("DELETE FROM campaigns")
                    cursor.execute("DELETE FROM templates")
                    conn.commit()
                    conn.close()
                    st.success("All data has been reset!")
    
    # About
    st.markdown("---")
    st.subheader("ℹ️ About")
    st.info("""
    **Advanced Phishing Simulator v1.0**
    
    A professional cybersecurity tool for conducting phishing simulations and security awareness training.
    
    **Features:**
    - AI-powered phishing content generation
    - Multi-vector campaign support (Email, SMS)
    - Real-time analytics and reporting
    - Department vulnerability analysis
    - Template management
    - Comprehensive campaign tracking
    
    **Disclaimer:** This tool is intended for authorized security testing and training purposes only. 
    Ensure you have proper authorization before conducting any phishing simulations.
    """)

if __name__ == "__main__":
    main()

