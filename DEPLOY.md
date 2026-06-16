# Deploying Coding Bootcamp Builder to Streamlit Community Cloud

Follow these steps to deploy your application live to the web for free using Streamlit Community Cloud.

## Prerequisites

1. A **GitHub** account.
2. A **Streamlit Community Cloud** account (sign up at [share.streamlit.io](https://share.streamlit.io/) using your GitHub account).

---

## Step 1: Push the Project to GitHub

1. Initialize git in the project directory:
   ```bash
   git init
   ```
2. Create a `.gitignore` file so you don't commit your local `.env` file containing secrets:
   ```bash
   echo ".env" >> .gitignore
   echo "__pycache__/" >> .gitignore
   echo "*.pyc" >> .gitignore
   ```
3. Commit and push the code:
   ```bash
   git add .
   git commit -m "Initial commit for Coding Bootcamp Builder"
   ```
4. Create a new repository on GitHub (e.g. `coding-bootcamp-builder`) and link it:
   ```bash
   git remote add origin <your-github-repo-url>
   git branch -M main
   git push -u origin main
   ```

---

## Step 2: Deploy on Streamlit Cloud

1. Log into [share.streamlit.io](https://share.streamlit.io/).
2. Click **Deploy an app** (or **New app**).
3. Select your repository, branch (`main`), and set the main file path to:
   ```text
   src/app.py
   ```
4. Click **Advanced settings...** before deploying.
5. In the **Secrets** section, add your Gemini API Key as follows:
   ```toml
   GEMINI_API_KEY = "your-actual-gemini-api-key"
   ```
6. Click **Save** and then click **Deploy!**

Streamlit will automatically build the container, install the dependencies listed in `requirements.txt`, inject the secrets, and launch your application live.
