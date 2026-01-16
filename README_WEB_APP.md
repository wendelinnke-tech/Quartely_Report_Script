# Service Renewals Analyzer - Web App

A beautiful, easy-to-use web application for analyzing service renewal data. Upload your Excel file and get instant quarterly summaries with downloadable reports.

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white)

## 🌟 Features

- **📤 Easy Upload**: Drag-and-drop your Excel file
- **📊 Interactive Dashboard**: View your data in beautiful tables and charts
- **📅 Year Selection**: Filter data by year
- **📈 Visual Charts**: See quarterly breakdowns at a glance
- **💾 Export Reports**: Download professionally formatted Excel reports
- **📱 Mobile Friendly**: Works on desktop, tablet, and phone
- **🚀 No Installation**: Runs entirely in your browser
- **🔒 Secure**: Your data stays private (runs on your session)

## 🖥️ Live Demo

Once deployed, your app will have a URL like:
```
https://your-app-name.streamlit.app
```

## 🎯 What It Does

Analyzes your service renewals and categorizes them into:

- **Pending** - Items awaiting renewal decision
- **Renewed** - Successfully renewed items
- **Decline Coverage** - Coverage was declined
- **Deinstalled** - Items that were deinstalled

Results are broken down by quarter (Q1, Q2, Q3, Q4) with totals.

## 📋 Requirements

Your Excel file should have these columns:
- **End Date** - Date field (determines quarter)
- **Renewed** - Status field (Pending/Renewed/Decline Coverage/Deinstalled)

Example:
| Account Name | End Date   | Renewed          |
|-------------|------------|------------------|
| Company A   | 2025-01-15 | Renewed          |
| Company B   | 2025-03-20 | Pending          |
| Company C   | 2025-06-10 | Decline Coverage |

## 🚀 Quick Start - Deploy Online (FREE)

### Option 1: Streamlit Cloud (Recommended)

**5-Minute Setup:**

1. **Create GitHub Account** (if needed)
   - Go to https://github.com
   - Sign up free

2. **Create New Repository**
   - Click "New repository"
   - Name: `service-renewals-analyzer`
   - Set to Public
   - Create repository

3. **Upload Files**
   - Upload `streamlit_app.py`
   - Upload `requirements.txt`
   - Commit changes

4. **Deploy to Streamlit**
   - Go to https://share.streamlit.io
   - Sign in with GitHub
   - Click "New app"
   - Select your repository
   - Main file: `streamlit_app.py`
   - Deploy!

5. **Share Your App**
   - Get your URL: `https://[your-app].streamlit.app`
   - Share with your team!

**Cost:** 100% FREE (no credit card needed)

### Option 2: Run Locally

```bash
# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run streamlit_app.py
```

Opens at `http://localhost:8501`

## 📖 How to Use

1. **Upload File** - Click or drag your Excel file
2. **Select Sheet** - Choose which sheet to analyze
3. **Pick Year** - Select the year to analyze (default: 2025)
4. **View Results** - See your quarterly summary instantly
5. **Download Report** - Click to download formatted Excel report

## 📊 Sample Output

```
2025 Service Renewals Summary
===============================================
Quarter  Pending  Renewed  Decline  Deinstalled  Total
-------  -------  -------  -------  -----------  -----
2025Q1        11       22        3            1     37
2025Q2        16        8        2            1     27
2025Q3        17        8        5            5     35
2025Q4        20       10        3            0     33
-------  -------  -------  -------  -----------  -----
TOTAL         64       48       13            7    132
```

## 🎨 Screenshots

The app includes:
- Clean, professional interface
- Color-coded summary tables
- Interactive bar charts
- Real-time metrics display
- One-click Excel download

## 🛠️ Tech Stack

- **Streamlit** - Web framework
- **Pandas** - Data processing
- **OpenPyXL** - Excel formatting
- **Python 3.8+** - Programming language

## 📁 Project Structure

```
service-renewals-analyzer/
├── streamlit_app.py        # Main web application
├── requirements.txt        # Python dependencies
├── DEPLOYMENT_GUIDE.md     # Detailed deployment instructions
└── README.md              # This file
```

## 🔧 Configuration

Edit these settings in the app sidebar:
- **Year to Analyze** - Select which year to filter (2020-2030)

## 💡 Tips

- **File Size**: Works with files up to 200MB
- **Performance**: Processes 1000s of rows instantly
- **Privacy**: Data is processed in your session only
- **Updates**: Just push to GitHub to update your deployed app

## 🤝 Support

**Deployment Issues?**
- See [DEPLOYMENT_GUIDE.md](DEPLOYMENT_GUIDE.md)
- Streamlit Docs: https://docs.streamlit.io
- Community: https://discuss.streamlit.io

**App Issues?**
- Check your Excel file format
- Ensure required columns exist
- Try with sample data first

## 📝 License

Free to use and modify for your business needs.

## 🎯 Use Cases

Perfect for:
- Service renewal tracking
- Contract management
- Subscription analysis
- Quarterly reporting
- Sales pipeline review

## 🚀 What's Next?

Future enhancements could include:
- Multiple file upload
- Historical trend analysis
- Email notifications
- Custom date ranges
- PDF report generation
- API integration

## 📧 Questions?

See the DEPLOYMENT_GUIDE.md for step-by-step instructions or consult the Streamlit documentation.

---

**Made with ❤️ using Streamlit**

Deploy in 5 minutes • Free Forever • No Coding Required
