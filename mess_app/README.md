# Mess Requisition Portal — Deployment Guide

## Files in this folder
```
mess_app/
├── app.py              ← backend server
├── requirements.txt    ← Python packages
├── render.yaml         ← Render hosting config
├── README.md           ← this file
├── data/               ← requests stored here (auto-created)
└── templates/
    └── index.html      ← the web app
```

## Admin Password
Default password: **mess2026**
To change it: open `app.py`, find line:
```python
ADMIN_PASSWORD = 'mess2026'
```
Change to your own password and save.

---

## How to Host FREE on Render.com (Step by Step)

### Step 1 — Create a GitHub account
Go to https://github.com and sign up (free).

### Step 2 — Upload this project to GitHub
1. Click **"New repository"** on GitHub
2. Name it: `mess-requisition`
3. Click **"Create repository"**
4. Upload all files from this folder (drag & drop on the GitHub page)
5. Click **"Commit changes"**

### Step 3 — Create a Render account
Go to https://render.com and sign up with your GitHub account (free).

### Step 4 — Deploy on Render
1. Click **"New +"** → **"Web Service"**
2. Connect your GitHub repo `mess-requisition`
3. Render will auto-detect settings from `render.yaml`
4. Click **"Create Web Service"**
5. Wait 2-3 minutes for deployment

### Step 5 — Get your link
Render gives you a free link like:
`https://mess-requisition-portal.onrender.com`

Share this link with everyone — staff submit requests, chairman logs in to manage!

---

## Notes
- Data is stored in a JSON file on Render's disk (persists forever)
- Free Render plan: app sleeps after 15 min inactivity (first load may take 30 sec to wake up)
- To avoid sleeping: upgrade to Render's $7/month plan, or use UptimeRobot (free) to ping it every 10 min
