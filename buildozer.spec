# buildozer.spec - LEKHAFLOW MOBILE
# Fixed and optimized for your app

[app]

# -------------------------------------------------------------
# BASIC APP INFO
# -------------------------------------------------------------
title = LekhaFlow
package.name = lekhaflow
package.domain = org.lekhaflow

version = 1.0.0

# -------------------------------------------------------------
# SOURCE FILES
# -------------------------------------------------------------
source.dir = . 
source.main = main.py

# Include ALL your app files
source.include_exts = py,png,jpg,jpeg,kv,atlas,ttf,html,js,css,json,xml
source.include_patterns = *.py,*.html,*.css,*.js,*.json,*.txt,*.pdf,*.ttf,*.otf

# Exclude build folders
source.exclude_dirs = tests, bin, venv, __pycache__, .git, archive, logs, temp_uploads

# -------------------------------------------------------------
# REQUIREMENTS - ALL YOUR DEPENDENCIES
# -------------------------------------------------------------
requirements = python3==3.11.0,kivy==2.3.1,pywebview,requests,google-generativeai,pdfplumber,PyMuPDF,pillow,pytesseract,openpyxl,pandas,flask,flask-cors,celery,redis,httpx,pydantic,python-jose,passlib,bcrypt,pdf2image,pathlib,typing-extensions,datetime,json,re,os,sys,time,threading,concurrent.futures,subprocess,webbrowser,tkinterdnd2,tk,traceback,logging,urllib3,socket,xml.etree.ElementTree

# -------------------------------------------------------------
# ANDROID CONFIGURATION
# -------------------------------------------------------------
orientation = portrait
fullscreen = 0

# Android API Levels
android.api = 33
android.minapi = 21
android.ndk_api = 21

# Permissions
android.permissions = INTERNET,READ_EXTERNAL_STORAGE,WRITE_EXTERNAL_STORAGE,CAMERA,MANAGE_EXTERNAL_STORAGE

# Enable AndroidX (required for modern Android)
android.enable_androidx = True

# Android architectures
android.archs = armeabi-v7a, arm64-v8a

# Allow backup
android.allow_backup = True

# Presplash (optional - add your own images)
# presplash.filename = %(source.dir)s/data/presplash.png
# icon.filename = %(source.dir)s/data/icon.png

# -------------------------------------------------------------
# ADD ALL YOUR PYTHON FILES (VERY IMPORTANT!)
# -------------------------------------------------------------
# These lines ensure ALL your files are included
android.add_src = .

# -------------------------------------------------------------
# LOGGING
# -------------------------------------------------------------
log_level = 2

[buildozer]
log_level = 2
warn_on_root = 1