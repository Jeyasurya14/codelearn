# Deployment Guide (Manual Setup)

This guide covers the manual deployment of the **Coding Platform** application.

## 1. Backend Deployment (Render)

We use [Render](https://render.com) for hosting the FastAPI backend and PostgreSQL database.

### Prerequisites
- Create a [Render account](https://render.com).
- Connect your GitHub repository to Render.

### Step 1: Create Database
1. Go to your [Render Dashboard](https://dashboard.render.com).
2. Click **New +** and select **PostgreSQL**.
3. **Name**: `coding-platform-db` (or any name you prefer).
4. **Environment**: `Production`.
5. **Region**: Choose the one closest to your users (e.g., Singapore, Frankfurt).
6. **Plan**: Select **Free** (for hobby projects) or a paid plan.
7. Click **Create Database**.
8. **Copy the `Internal Database URL`** from the details page. You will need this for the Web Service.

### Step 2: Create Web Service
1. Go to your [Render Dashboard](https://dashboard.render.com).
2. Click **New +** and select **Web Service**.
3. Connect your repository (`coding-platform`).
4. **Name**: `coding-platform-backend`.
5. **Region**: **Must be the same as your database**.
6. **Runtime**: **Docker**.
7. **Branch**: `main` (or your default branch).
8. **Build Command**: `docker build -t backend .` (Render usually detects this automatically).
9. **Start Command**: `sh -c "uvicorn app.main:app --host 0.0.0.0 --port $PORT"`
10. **Environment Variables**:
    Scroll down to "Environment Variables" and add these:
    - `PYTHON_VERSION`: `3.10.0`
    - `DATABASE_URL`: Paste the **Internal Database URL** you copied earlier.
    - `SECRET_KEY`: Generate a random secret string (e.g., use `openssl rand -hex 32` locally or a generator).
    - `ALLOWED_HOSTS`: `*` (or your frontend domain).
    - `CORS_ORIGINS`: `*` (or your frontend domain).

11. Click **Create Web Service**.

### Verification
- Wait for the deployment to finish (it may take a few minutes).
- Visit the service URL provided by Render (e.g., `https://coding-platform-backend.onrender.com/docs`) to verify the API is running and Swagger UI loads.

## 2. Frontend Deployment (Expo)

We use [Expo Application Services (EAS)](https://expo.dev/eas) to build and update the Android app.

### Prerequisites
- Create an [Expo account](https://expo.dev).
- Install EAS CLI: `npm install -g eas-cli`
- Login: `eas login`

### Configuration
- `eas.json`: Defines build profiles (`development`, `preview`, `production`).
- `app.json`: Defines app metadata.

### Steps to Build (Android APK/AAB)
1. **Configure Project**:
   Run this once to link your project to EAS:
   ```powershell
   eas build:configure
   ```

2. **Build for Production (AAB for Play Store)**:
   ```powershell
   eas build --platform android --profile production
   ```

3. **Build for Testing (APK)**:
   ```powershell
   eas build --platform android --profile preview
   ```

### Steps to Update (Over-the-Air)
To publish a JS update without rebuilding the native binary:
```powershell
eas update --branch production
```
