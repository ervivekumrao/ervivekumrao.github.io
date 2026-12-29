# Privacy Policy for Child Safe

*Effective date: December 29, 2026*  
*Last updated: December 29, 2026*

**Child Safe** (`control.child.device`, version `3.2.0`, build `63`) is developed by Vivek Umrao. Child Safe is declared in its Android manifest as a child monitoring and parental control application (`isMonitoringTool = child_monitoring`), intended solely for parents and legal guardians managing their own children's Android devices with appropriate authority and disclosure.

## 1. Overview
This Privacy Policy explains how Child Safe collects, uses, stores, protects, and deletes information in **Parent** and **Child (Kid)** modes. **We do not sell personal information to third parties, and we do not display third-party advertisements.** Advertising ID permissions (`AD_ID`, `ACCESS_ADSERVICES_AD_ID`, `ACCESS_ADSERVICES_ATTRIBUTION`) are explicitly removed at build time.

## 2. Information We Collect and Process
- **Account & Profile Information:** Email address and password (via Firebase Authentication for sign-up, sign-in, email verification, and password resets), parent/child display names, and optional profile photos (cropped locally, max 2 MB). App PIN and Smart PIN typing-rhythm profiles (4-sample verification) are stored locally using hardware-backed/encrypted storage where available. Language, theme, and Material You preferences are stored locally.
- **Device Information & Status (Child Devices):** Device model, brand, Android OS version, Child Safe version, Device Owner status, battery level, connectivity type, connected Wi-Fi network name, last-seen heartbeat, and policy states (Kiosk Mode, uninstall protection, app hiding, restrictions, permission overrides).
- **Installed Applications & Usage Statistics:** Installed app labels, package names, system/user status, visibility/suspension state, and daily/weekly/monthly usage totals used to enforce limits and render charts.
- **Location Information:** Last known and real-time GPS coordinates when requested by the parent, plus periodic route snapshots (15m–24h duration at 5m/10m intervals) powered by Google Play Services Location and rendered using Google Maps SDK.
- **Communication & Contact Logs (Child Devices):** When enabled and permitted in the build track, call logs (numbers, contact names if available, type, timestamp, duration), SMS messages (sender/recipient metadata and content synced for parent review), and contacts (display names and phone numbers).
- **Diagnostics, Crash Reporting & Analytics:** Firebase Crashlytics collects crash stack traces, device metadata, OS version, and app state at the time of a crash. Firebase Analytics collects standard app-usage and diagnostic telemetry.
- **Demo Mode Data:** Selecting **Try Demo** loads mock data generated locally on the device. No data is read from or written to live Firebase databases during Demo Mode.

## 3. How We Use Information
We use information exclusively to:
1. Authenticate parent accounts and verify email addresses.
2. Synchronize policies, screen-time limits, schedules, Kiosk Mode allow-lists, restrictions, and remote commands (lock, reboot, password change) between Parent and Child devices.
3. Display device health, usage charts, location maps, call logs, SMS logs, and contacts to the authenticated parent.
4. Deliver push commands and notifications via Firebase Cloud Messaging (FCM).
5. Check for and verify app updates (Google Play In-App Updates on Play Store builds; SHA-256 verified APK updates on direct/update builds).
6. Diagnose crashes and maintain service reliability.

## 4. Third-Party Services & SDKs
Child Safe uses:
- **Firebase Authentication** (sign-in, email verification, password reset)
- **Firebase Realtime Database** (sync of status, policies, commands, usage, location, and logs)
- **Firebase Cloud Messaging (FCM)** (push delivery of commands and notifications)
- **Firebase Crashlytics** (crash diagnostics)
- **Firebase Analytics** (standard app usage and diagnostic telemetry)
- **Google Play Services Location** & **Google Maps SDK** (location and route rendering)
- **Google Play In-App Updates** (Play Store updates)

## 5. Android Permissions (By Build Track)
- **Base / Play Store manifest:** `INTERNET`, `ACCESS_NETWORK_STATE`, `ACCESS_WIFI_STATE`, `SYSTEM_ALERT_WINDOW` (lock countdown and self-update overlays), `RECEIVE_BOOT_COMPLETED`, and `BIND_DEVICE_ADMIN` (component permission for Device Owner management). **No Accessibility Service** is declared in the base manifest.
- **Direct / Update & Debug manifests:** Additionally declare permissions for location (`ACCESS_FINE_LOCATION`, `ACCESS_COARSE_LOCATION`, `ACCESS_BACKGROUND_LOCATION`), call logs/SMS/contacts/phone, `PACKAGE_USAGE_STATS`, `QUERY_ALL_PACKAGES`, notifications, biometrics, foreground services, device-policy permissions, and self-update APK installation (`REQUEST_INSTALL_PACKAGES`).

## 6. Storage, Security & Account Model
- **Access Control:** Firebase Realtime Database rules restrict access to a user's subtree to authenticated requests matching that account's UID. In version `3.2.0`, both the Parent device and linked Child devices authenticate using the same parent Firebase account; per-child anonymous identity isolation and zero-knowledge end-to-end encryption are planned for a future version and are **not yet active**.
- **Encryption:** Data in transit uses HTTPS/TLS. Sensitive payloads and local secrets use AES-256-GCM, RSA-OAEP-2048 (device-bound PIN delivery), PBKDF2 key derivation, and Android Keystore-backed encryption. Direct/update APKs are verified via SHA-256 checksum before install prompts.
- **Local Caching & Backups:** Data is cached locally using Room and SharedPreferences. Android Auto Backup and Device Transfer are disabled (`android:allowBackup="false"`).

## 7. Data Retention & Deletion
- **Call Logs & SMS Rolling Window:** A background job runs every 24 hours (when online) and automatically deletes Call Log and SMS records older than **30 days** from Firebase Realtime Database.
- **Manual Deletion:** Parents can permanently delete selected records or clear history for Call Logs, SMS, and Contacts from the Parent app.
- **Device Unenrollment:** Using **End Device Management** on the child device signs out, clears local data, removes restrictions, restores app states, and relinquishes Device Owner status. **Account Sign Out** signs out and clears local data while keeping Device Owner active.
- **In-App Account Deletion:** Parents can permanently delete their account from **Profile → Delete Account**. After password re-authentication, Child Safe deletes the entire account subtree (including linked child devices, policies, logs, and settings) from Firebase Realtime Database, deletes the Firebase Auth account, and clears local app data.

## 8. Children's Privacy
Child Safe is a parent-controlled tool intended to be set up and operated by a parent or legal guardian, not independently by children. Parents must provide any required notices and obtain consent under applicable laws (such as COPPA, GDPR-K, or local privacy laws) before enrolling a child's device.

## 9. Changes to This Policy
We may update this Privacy Policy as features, Android APIs, or third-party services evolve. The "Last updated" date at the top reflects the most recent revision.

## 10. Contact Us
For questions about this Privacy Policy, data deletion requests, or security concerns:

- **Developer:** Vivek Umrao
- **Email:** `manuscriptcode@gmail.com`
