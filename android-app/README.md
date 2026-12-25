# Courses Checker for Android

This Android app is a small WebView wrapper for the existing Courses Checker website. The Flask application, accounts, payment flow, and PWA remain the source of truth; the wrapper does not duplicate backend logic.

## Build a local debug APK

From PowerShell at the repository root (with Android Studio/JDK 17+ and Android SDK installed):

```powershell
Set-Location android-app
./gradlew.bat assembleDebug
```

The Gradle wrapper downloads Gradle 8.13 on the first build. The APK is written to `app/build/outputs/apk/debug/app-debug.apk` and is signed with the local debug key for testing. It is not a Play Store release APK.

To install on a connected Android device after enabling USB debugging:

```powershell
adb install -r app\build\outputs\apk\debug\app-debug.apk
```

## Release signing

Before publishing, configure an owner-controlled release signing key through local environment variables or a secret store. Do not commit a keystore or its passwords. Verify the application identifier and store listing before release.

## Capabilities and limits

- Loads the production site over HTTPS and keeps navigation on the Courses Checker domain inside the app.
- Sends external links to Android apps/browser.
- Supports website file selection and downloads.
- Uses Android WebView storage and the website's existing service worker/PWA behaviour. Offline availability depends on what the site has cached; the wrapper cannot make uncached server features work offline.
- This is a WebView APK, not a separate native implementation.
