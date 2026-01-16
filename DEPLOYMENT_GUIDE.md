# Deployment Guide - Service Renewals Analyzer

## Option 1: Streamlit Cloud (Recommended - FREE)

### Steps to Deploy:

1. **Create a GitHub Account** (if you don't have one)
   - Go to https://github.com
   - Sign up for free

2. **Create a New Repository**
   - Click "New repository"
   - Name it: `service-renewals-analyzer`
   - Make it Public
   - Click "Create repository"

3. **Upload Files to GitHub**
   - Upload these files to your repository:
     - `streamlit_app.py`
     - `requirements.txt`
   
   You can drag and drop files directly on GitHub's web interface.

4. **Deploy to Streamlit Cloud**
   - Go to https://share.streamlit.io
   - Sign in with your GitHub account
   - Click "New app"
   - Select your repository: `service-renewals-analyzer`
   - Main file path: `streamlit_app.py`
   - Click "Deploy!"

5. **Done!** 
   - Your app will be live in 2-3 minutes
   - You'll get a URL like: `https://your-app.streamlit.app`
   - Share this URL with anyone who needs to use the tool

### Cost: 100% FREE
- No credit card required
- Unlimited usage for public apps

---

## Option 2: Replit (Alternative)

### Steps:

1. Go to https://replit.com
2. Create account (free)
3. Click "Create Repl"
4. Choose "Python"
5. Upload your files
6. Add to `.replit` file:
   ```
   run = "streamlit run streamlit_app.py"
   ```
7. Click "Run"
8. Your app will be live with a shareable URL

### Cost: FREE tier available

---

## Option 3: Hugging Face Spaces

### Steps:

1. Go to https://huggingface.co/spaces
2. Create account (free)
3. Click "Create new Space"
4. Choose "Streamlit" as the SDK
5. Upload your files
6. Your app deploys automatically

### Cost: FREE

---

## Recommended: Streamlit Cloud

**Why?**
- Easiest to use
- Best for data apps
- Automatic updates when you push to GitHub
- Professional URLs
- Great documentation

---

## Local Testing (Before Deployment)

To test locally on your computer:

```bash
# Install requirements
pip install -r requirements.txt

# Run the app
streamlit run streamlit_app.py
```

The app will open in your browser at `http://localhost:8501`

---

## Features of Your Web App

✅ Drag-and-drop Excel file upload
✅ Year selection
✅ Interactive table display
✅ Visual charts
✅ Download formatted Excel report
✅ Mobile-friendly
✅ No installation needed for users

---

## Sharing Your App

Once deployed, you can:
- Share the URL with colleagues
- Embed in your company intranet
- Add to bookmarks
- Works on any device (desktop, tablet, phone)

---

## Need Help?

- Streamlit Docs: https://docs.streamlit.io
- Deployment Guide: https://docs.streamlit.io/streamlit-community-cloud/deploy-your-app
- Community Forum: https://discuss.streamlit.io
