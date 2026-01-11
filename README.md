# Residents Analytics Dashboard - Streamlit Deployment Guide

A beautiful, interactive analytics dashboard for healthcare facility resident data built with Streamlit and Plotly.

## 📁 Files Required

1. **app.py** - Main Streamlit application
2. **requirements.txt** - Python dependencies
3. **residents_csv.csv** - Your resident data CSV file

## 🚀 Deployment Steps (Streamlit Cloud - FREE)

### Step 1: Prepare Your Repository

1. Create a **new repository** on GitHub:
   - Go to https://github.com/new
   - Name it: `residents-analytics-dashboard`
   - Make it **Public** (required for free Streamlit Cloud)
   - Click "Create repository"

2. **Upload your files** to the repository:
   - Click "uploading an existing file"
   - Upload these 3 files:
     - `app.py`
     - `requirements.txt`
     - `residents_csv.csv`
   - Click "Commit changes"

### Step 2: Deploy on Streamlit Cloud

1. Go to **https://share.streamlit.io/**

2. Click **"New app"**

3. Fill in the deployment form:
   - **Repository**: Select your `residents-analytics-dashboard` repository
   - **Branch**: `main` (or `master`)
   - **Main file path**: `app.py`
   - **App URL** (optional): Choose a custom URL like `residents-analytics`

4. Click **"Deploy!"**

5. Wait 2-3 minutes for deployment to complete ⏱️

6. Your dashboard will be live at:
   `https://[your-app-name].streamlit.app`

## 🖥️ Local Development (Optional)

If you want to test locally before deploying:

### Prerequisites
- Python 3.8 or higher
- pip package manager

### Installation Steps

1. **Create project folder:**
```bash
mkdir residents-dashboard
cd residents-dashboard
```

2. **Add your files:**
   - Copy `app.py`, `requirements.txt`, and `residents_csv.csv` to this folder

3. **Create virtual environment (recommended):**
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

4. **Install dependencies:**
```bash
pip install -r requirements.txt
```

5. **Run the app:**
```bash
streamlit run app.py
```

6. **Open in browser:**
   - The app will automatically open at `http://localhost:8501`
   - Or manually navigate to that URL

## 📊 Features

### Interactive Visualizations
- 📈 12 different chart types (pie, bar, line, scatter)
- 🎨 Beautiful gradient color schemes
- 🖱️ Hover interactions and animations
- 📱 Fully responsive design

### Advanced Filtering
- 🔍 Search by resident name
- 📊 Filter by status, category, gender
- 📅 Age range slider
- 🔄 Reset all filters instantly

### Key Metrics
- 👥 Total residents count
- ✅ Active residents percentage
- 📅 Average age calculation
- 🧠 Dementia care statistics

### Data Export
- 📥 Download filtered data as CSV
- 📋 View detailed resident table
- 📊 Export up to 100 records at a time

## 🎨 Design Features

- **Premium Typography**: Crimson Pro serif + Work Sans sans-serif
- **Color Palette**: Ocean blue, coral, sage green with cream backgrounds
- **Smooth Animations**: Gradient effects and hover states
- **Professional Layout**: Clean, modern, healthcare-focused design

## 🔧 Troubleshooting

### Issue: "No module named 'streamlit'"
**Solution:** Install dependencies using `pip install -r requirements.txt`

### Issue: "FileNotFoundError: residents_csv.csv"
**Solution:** Make sure `residents_csv.csv` is in the same folder as `app.py`

### Issue: Deployment failed on Streamlit Cloud
**Solution:** 
- Check that your repository is Public
- Ensure all 3 files are committed to GitHub
- Verify file names match exactly (case-sensitive)

### Issue: Charts not displaying
**Solution:** 
- Check browser console for errors
- Try refreshing the page
- Clear browser cache

## 📝 Updating the Dashboard

### To update data:
1. Replace `residents_csv.csv` in your repository
2. Commit and push changes
3. Streamlit Cloud will automatically redeploy

### To modify the app:
1. Edit `app.py` locally
2. Test with `streamlit run app.py`
3. Commit and push to GitHub
4. Auto-deployment will trigger

## 🌐 Sharing Your Dashboard

Once deployed, share your dashboard URL:
- **Public URL**: `https://[your-app-name].streamlit.app`
- The dashboard is accessible to anyone with the link
- No login required for viewers
- Data updates automatically when CSV is updated

## 📱 Mobile Access

The dashboard is fully responsive and works on:
- 📱 Smartphones (iOS & Android)
- 💻 Tablets
- 🖥️ Desktop computers
- All modern browsers

## 🔐 Data Privacy Notes

- Data is stored in your GitHub repository
- Dashboard is publicly accessible if repository is public
- For private data, use a **private repository** + Streamlit Cloud Teams plan
- Consider removing sensitive information before public deployment

## 💡 Tips for Best Results

1. **Data Quality**: Ensure CSV file is properly formatted
2. **File Size**: Keep CSV under 100MB for optimal performance
3. **Updates**: Push updates during low-traffic hours
4. **Monitoring**: Check Streamlit Cloud dashboard for usage stats
5. **Customization**: Modify colors in `COLORS` dictionary in `app.py`

## 📞 Support

For issues with:
- **Streamlit**: https://docs.streamlit.io/
- **GitHub**: https://docs.github.com/
- **Plotly Charts**: https://plotly.com/python/

## 🎯 Quick Start Summary

1. ✅ Create GitHub repository
2. ✅ Upload 3 files (app.py, requirements.txt, residents_csv.csv)
3. ✅ Go to share.streamlit.io
4. ✅ Connect repository and deploy
5. ✅ Share your dashboard URL!

**Estimated Time**: 10-15 minutes from start to live deployment

---

Built with ❤️ using Streamlit, Plotly, and Pandas
