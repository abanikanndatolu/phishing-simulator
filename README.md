# 🎣 Advanced Phishing Campaign Simulator

A professional-grade cybersecurity tool for conducting sophisticated phishing simulations and security awareness training. This tool enables security professionals to create, manage, and analyze phishing campaigns to assess organizational vulnerability to social engineering attacks.

## 🌟 Features

### AI-Powered Content Generation
- **Intelligent Email Templates**: Leverages advanced content generation to create highly realistic phishing emails
- **Dynamic Content Adaptation**: Automatically customizes content based on target demographics and organizational context
- **Multi-Vector Support**: Email phishing, SMS phishing (Smishing), with extensible architecture for additional vectors
- **Contextual Personalization**: Incorporates target-specific information for maximum realism

### Campaign Management
- **Comprehensive Campaign Creation**: Full-featured campaign builder with target management
- **Real-Time Monitoring**: Live tracking of campaign metrics and target interactions
- **Scheduled Campaigns**: Automated campaign execution with flexible scheduling options
- **Multi-Campaign Support**: Manage multiple concurrent campaigns with different objectives

### Advanced Analytics
- **Detailed Performance Metrics**: Click-through rates, credential submission rates, attachment downloads
- **Vulnerability Assessment**: Identify high-risk individuals and departments
- **Trend Analysis**: Track security awareness improvements over time
- **Comparative Analysis**: Compare effectiveness across different campaign types and templates

### Professional Reporting
- **Executive Dashboards**: High-level overview for management stakeholders
- **Detailed Analytics**: In-depth analysis for security teams
- **Export Capabilities**: CSV and JSON export for integration with other tools
- **Custom Report Generation**: Tailored reports for different audiences

## 🚀 Quick Start

### Prerequisites
- Python 3.11 or higher
- pip package manager
- 2GB RAM minimum (4GB recommended)
- Modern web browser

### Installation

1. **Clone the Repository**
   ```bash
   git clone <repository-url>
   cd phishing-simulator
   ```

2. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Launch the Application**
   ```bash
   streamlit run app.py
   ```

4. **Access the Interface**
   Open your web browser and navigate to `http://localhost:8501`

## 📖 User Guide

### Creating Your First Campaign

1. **Navigate to Campaign Creation**
   - Access the "Create Campaign" section from the sidebar
   - Choose your campaign type (Email Phishing, SMS Phishing, or Combined)

2. **Configure Campaign Settings**
   - **Campaign Name**: Provide a descriptive name for tracking
   - **Template Type**: Select from pre-built templates or create custom content
   - **Target Domain**: Specify the domain to mimic for authenticity

3. **Add Targets**
   - **Manual Entry**: Add individual targets with email, name, and department
   - **CSV Upload**: Bulk import targets from spreadsheet
   - **Test Data Generation**: Create synthetic targets for testing

4. **Customize Content**
   - **Email Subject**: Craft compelling subject lines
   - **Email Body**: Customize the message content with dynamic placeholders
   - **Landing Pages**: Configure credential harvesting pages

5. **Launch Campaign**
   - Review all settings and target lists
   - Schedule immediate launch or set future execution time
   - Monitor real-time results from the dashboard

### Managing Active Campaigns

The campaign management interface provides comprehensive control over all active and completed campaigns:

- **Status Monitoring**: Real-time updates on campaign progress
- **Target Interaction Tracking**: See which targets have engaged with campaigns
- **Performance Metrics**: Live analytics on campaign effectiveness
- **Campaign Controls**: Pause, resume, or terminate campaigns as needed

### Analyzing Results

The analytics dashboard offers multiple views of campaign performance:

- **Overview Metrics**: High-level statistics and trends
- **Department Analysis**: Vulnerability assessment by organizational unit
- **Template Effectiveness**: Comparison of different phishing approaches
- **Individual Target Results**: Detailed interaction history

## 🛡️ Security and Ethics

### Ethical Use Guidelines

This tool is designed exclusively for authorized security testing and training purposes. Users must:

- **Obtain Proper Authorization**: Ensure written permission before conducting any phishing simulations
- **Follow Legal Requirements**: Comply with all applicable laws and regulations
- **Respect Privacy**: Handle target data responsibly and securely
- **Educational Focus**: Use results to improve security awareness, not to penalize individuals

### Data Protection

The application implements several security measures:

- **Local Data Storage**: All campaign data stored locally in SQLite database
- **No External Data Transmission**: Sensitive information never leaves your environment
- **Secure Credential Handling**: Captured credentials are hashed and stored securely
- **Access Controls**: Administrative functions require proper authentication

### Responsible Disclosure

If you discover security vulnerabilities in this tool, please report them responsibly through appropriate channels.

## 🔧 Configuration

### Email Settings

For production use, configure SMTP settings in the Settings panel:

```python
SMTP_SERVER = "your-smtp-server.com"
SMTP_PORT = 587
SMTP_USERNAME = "your-username"
SMTP_PASSWORD = "your-password"
```

### Advanced Configuration

The application supports various configuration options:

- **Campaign Limits**: Set maximum targets per campaign
- **Retention Policies**: Configure data retention periods
- **Notification Settings**: Set up alerts for campaign events
- **Integration Options**: Connect with existing security tools

## 📊 Template Library

### Pre-Built Templates

The tool includes several professionally crafted templates:

1. **Urgent Security Alert**
   - Mimics legitimate security notifications
   - Creates sense of urgency for immediate action
   - Highly effective across all demographics

2. **Password Expiration Notice**
   - Leverages routine IT communications
   - Targets user familiarity with password policies
   - Particularly effective in corporate environments

3. **Invoice Scam**
   - Exploits financial concerns and urgency
   - Targets accounting and finance personnel
   - Incorporates realistic invoice details

4. **HR Document Request**
   - Leverages authority and compliance requirements
   - Targets all employee levels
   - Creates legitimate business context

5. **Software Update Notification**
   - Exploits security-conscious behavior
   - Targets technical users
   - Incorporates realistic update scenarios

### Custom Template Creation

Users can create custom templates with:

- **Dynamic Placeholders**: Automatic personalization
- **HTML Support**: Rich formatting and styling
- **Landing Page Integration**: Seamless credential harvesting
- **Multi-Language Support**: Localization capabilities

## 🎯 Best Practices

### Campaign Planning

Effective phishing simulations require careful planning:

- **Define Clear Objectives**: Establish specific goals for each campaign
- **Target Segmentation**: Customize approaches for different user groups
- **Timing Considerations**: Schedule campaigns for maximum realism
- **Follow-Up Training**: Plan educational responses to campaign results

### Content Development

Creating effective phishing content involves:

- **Authenticity**: Ensure content matches legitimate communications
- **Urgency**: Create appropriate sense of time pressure
- **Authority**: Leverage organizational hierarchy and trust
- **Relevance**: Align content with current events and business context

### Results Analysis

Maximize learning from campaign results:

- **Trend Identification**: Look for patterns across campaigns
- **Risk Assessment**: Identify high-risk individuals and departments
- **Training Prioritization**: Focus education efforts where most needed
- **Continuous Improvement**: Refine approaches based on results

## 🔍 Troubleshooting

### Common Issues

**Application Won't Start**
- Verify Python version (3.11+ required)
- Check all dependencies are installed
- Ensure port 8501 is available

**Database Errors**
- Check file permissions in application directory
- Verify SQLite is properly installed
- Clear browser cache and restart application

**Email Sending Issues**
- Verify SMTP configuration settings
- Check firewall and network connectivity
- Ensure proper authentication credentials

**Performance Issues**
- Monitor system resources during large campaigns
- Consider reducing concurrent target limits
- Optimize database queries for large datasets

### Support Resources

For additional support:

- Check the troubleshooting guide in the documentation
- Review common issues in the project repository
- Contact the development team for enterprise support

## 🚀 Advanced Features

### API Integration

The tool supports integration with external systems:

```python
# Example API usage
from phishing_simulator import CampaignAPI

api = CampaignAPI()
campaign = api.create_campaign(
    name="Q1 Security Test",
    template="urgent_security_alert",
    targets=target_list
)
api.launch_campaign(campaign.id)
```

### Custom Plugins

Extend functionality with custom plugins:

- **Template Engines**: Add new content generation methods
- **Notification Systems**: Integrate with existing alerting tools
- **Reporting Extensions**: Create custom report formats
- **Target Management**: Connect with HR systems and directories

### Enterprise Features

For large-scale deployments:

- **Multi-Tenant Support**: Separate campaigns by organization
- **Role-Based Access Control**: Granular permission management
- **Audit Logging**: Comprehensive activity tracking
- **High Availability**: Clustering and load balancing support

## 📈 Metrics and KPIs

### Key Performance Indicators

Track these essential metrics:

- **Overall Click Rate**: Percentage of targets who clicked malicious links
- **Credential Submission Rate**: Percentage who entered credentials
- **Attachment Download Rate**: Percentage who downloaded malicious files
- **Reporting Rate**: Percentage who reported suspicious emails
- **Time to Click**: Average time between email delivery and click

### Benchmarking

Industry benchmarks for comparison:

- **Average Click Rate**: 15-25% across industries
- **Credential Submission**: 5-15% of those who click
- **Improvement Over Time**: 20-40% reduction after training
- **Department Variations**: IT typically 5-10% lower than average

## 🔄 Updates and Maintenance

### Regular Maintenance

Keep your installation current:

- **Software Updates**: Regularly update dependencies
- **Template Refresh**: Update templates to reflect current threats
- **Database Maintenance**: Periodic cleanup of old campaign data
- **Security Patches**: Apply security updates promptly

### Version History

Track changes and improvements:

- **v1.0.0**: Initial release with core functionality
- **v1.1.0**: Added SMS phishing support
- **v1.2.0**: Enhanced analytics and reporting
- **v1.3.0**: API integration and plugin support

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🤝 Contributing

We welcome contributions to improve this tool:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Submit a pull request

### Development Setup

For developers:

```bash
# Clone repository
git clone <repository-url>
cd phishing-simulator

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install development dependencies
pip install -r requirements-dev.txt

# Run tests
python -m pytest tests/

# Start development server
streamlit run app.py --server.runOnSave true
```

## 📞 Support

For support and questions:

- **Documentation**: Comprehensive guides and tutorials
- **Community Forum**: User discussions and Q&A
- **Issue Tracker**: Bug reports and feature requests
- **Enterprise Support**: Professional support options available

---

**Disclaimer**: This tool is intended for authorized security testing and training purposes only. Users are responsible for ensuring proper authorization and compliance with all applicable laws and regulations. The developers assume no liability for misuse of this software.

**Author**: Tolulope Abanikannda  
**Version**: 1.0.0  
**Last Updated**: June 2025

