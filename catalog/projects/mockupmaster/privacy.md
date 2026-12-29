# Privacy Policy for Mockup Master

*Last updated: December 27, 2026*

**Mockup Master: Dev Tool** (`com.vivekumrao.mockupmaster`, version `2.0.0`, build `4`) is developed by Vivek Umrao. It is a developer and QA utility designed exclusively for adults (**18+**), not directed to children under 13, and not enrolled in Google Play's Families program.

## 1. Offline-First Mock Data
All synthetic contacts, SMS messages, and call logs generated, imported, or cleared by Mockup Master are created and processed **strictly on your Android device**.
- We **never** read, collect, log, or upload your real or mock contacts, SMS bodies, phone numbers, or call logs to any server.
- All mock data can be removed at any time using the in-app **Safe Mock Data Wipe** (always free and unlocked), clearing app storage, or uninstalling the app.

## 2. Services Used in the Current Release
Mockup Master integrates the following Google / Firebase services:
- **Google Play Billing:** Processes `pro_monthly` and `pro_annual` auto-renewing subscriptions. Payments are handled solely by Google Play; we never receive card or bank details.
- **Firebase Crashlytics:** Collects anonymized crash stack traces, OS version, and device model for stability. Contains no SMS text, phone numbers, contact names, or tokens.
- **Firebase Analytics (Opt-In Only):** Optional aggregated usage events (such as paywall view, purchase outcome, or limit reached). **Off by default** under **About → Share Usage Diagnostics**. Ad-ID collection and ad personalization are permanently disabled in the manifest, and event parameters redact emails, phone numbers, and file paths.
- **Firebase Remote Config:** Delivers bounds-clamped operational limits and feature switches (cached for 12 hours). Never decides subscription entitlement.
- **Firebase Authentication (Optional Google Sign-In):** Enables optional Cloud Backup & Sync across devices. No account is required to use the app.
- **Firebase Realtime Database (Optional):** Stores optional workspace settings backups under your account (`max 200 KB`). Contains theme, generator counts, countries, ranges, and filters **only** — never contacts, SMS, call logs, phone numbers, emails, or subscription entitlement.
- **Firebase App Check (Play Integrity):** Protects Firebase requests against tampering and abuse in release builds.

## 3. Android Permissions
- **`READ_CONTACTS` / `WRITE_CONTACTS`:** Insert and remove synthetic mock contacts isolated under Mockup Master's account type.
- **`READ_SMS` / `WRITE_SMS` / `RECEIVE_SMS` / `RECEIVE_MMS` / `RECEIVE_WAP_PUSH` / `SEND_SMS`:** Required when temporarily holding the default SMS role to write mock SMS threads. Restore your default SMS app after testing.
- **`READ_CALL_LOG` / `WRITE_CALL_LOG`:** Insert and remove synthetic call history records.
- **`POST_NOTIFICATIONS`:** Show task progress notifications and incoming SMS notifications while holding the default SMS role.
- **`FOREGROUND_SERVICE` / `FOREGROUND_SERVICE_DATA_SYNC`:** Keep long-running local generation/export tasks alive reliably.
- **`INTERNET`:** Used only for Google Play Billing, Firebase Crashlytics, Remote Config, App Check, opt-in Analytics, and optional Cloud Backup & Sync.

Android Auto Backup is disabled (`android:allowBackup="false"`).

## 4. Data Retention & Deletion
- **Local Mock Data:** Deleted anytime via the in-app **Clear** tool (always free), Android **Clear Storage**, or uninstalling the app.
- **Analytics:** Off by default. Toggle off anytime in **About** to stop collection immediately.
- **Purchase Records:** Retained by Google Play per legal and tax obligations. Manage or cancel subscriptions in **Google Play → Payments & subscriptions**.
- **Optional Cloud Account & Backup Deletion:** Open **About → Backup & Sync → Delete Account and Data** for immediate in-app deletion, or email `manuscriptcode@gmail.com` with subject `Mockup Master Account Deletion Request` (processed within 7 business days).

## 5. Security
- All network traffic uses TLS/HTTPS.
- Headless ADB CLI execution requires `android.permission.DUMP`, enforces caller UID checks, and enforces a revocable CLI token by default.
- Exported datasets are stored in app-private/app-specific storage and shared only via Android `FileProvider` when initiated by you.

## 6. Terms of Service
1. **Authorized Testing Only:** Use the app strictly on test devices and emulators you own or are authorized to test.
2. **No Fraud or Impersonation:** Do not generate deceptive messages to impersonate real banks, payment providers, government agencies, or individuals.
3. **No Warranty:** Provided "as is" for software development and QA purposes.
4. **Subscriptions:** Paid plans (`pro_monthly`, `pro_annual`) are billed and auto-renewed by Google Play until cancelled in Google Play settings.
5. **Updates:** This policy and terms may be updated as features evolve; check the "Last updated" date above.

## 7. Contact Us
If you have questions regarding this privacy policy or data deletion requests, please contact:
`manuscriptcode@gmail.com`
