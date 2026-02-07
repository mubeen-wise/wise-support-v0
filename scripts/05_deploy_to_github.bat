@echo off
:: Move to the project root directory (one level up from scripts)
cd /d "%~dp0.."

echo --- WiseBot GitHub Deployer (v2) ---
echo.

:: 1. Force Git Initialization (Safe)
if not exist ".git" (
    echo [INFO] Initializing Git repository...
    git init
) 

:: 2. Configure User (Local Repo Only) - Vital for first-time users!
:: This prevents the "Please tell me who you are" error
echo [INFO] Configuring local git identity...
git config user.email "admin@wise.live"
git config user.name "Wise Admin"

:: 3. Create/Switch to Main Branch
echo [INFO] Ensuring 'main' branch exists...
git checkout -b main 2>nul || git checkout main

:: 4. Add Files
echo [INFO] Adding files...
git add .
:: Check status
git status

:: 5. Commit
echo [INFO] Committing files...
git commit -m "Deploy: Wise.live Support System"

:: 6. Remote Configuration
echo.
echo [IMPORTANT] Enter your GitHub Repository URL (e.g., https://github.com/username/repo.git)
echo [NOTE] If you already entered it, just press Enter to use the existing one (if set).
set /p repo_url="Repository URL: "

if not "%repo_url%"=="" (
    echo [INFO] Setting remote origin...
    git remote remove origin >nul 2>&1
    git remote add origin %repo_url%
)

:: 7. Push
echo.
echo [INFO] Pushing to GitHub...
git push -u origin main

echo.
if %errorlevel% neq 0 (
    echo [ERROR] Push failed. Please check:
    echo 1. Your internet connection.
    echo 2. That the repository URL is correct.
    echo 3. That the repository is EMPTY (no README/License created on GitHub).
) else (
    echo [SUCCESS] Upload Complete! Refresh your GitHub page.
)

pause
