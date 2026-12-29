# Privacy Policy for TrustCheck

*Effective date: December 29, 2026*  
*Last updated: December 29, 2026*

**TrustCheck** ("we", "our", or "us") is an offline, privacy-first Android application (`umrao.trustcheck`, version `0.0.1`) developed by Vivek Umrao. This Privacy Policy explains how TrustCheck handles information when you use the app.

## 1. Offline by Design (Zero Internet Permission)
TrustCheck is built to operate **entirely offline**. The application explicitly removes `INTERNET` and `ACCESS_NETWORK_STATE` permissions at build time and enforces this automatically on the merged Android manifest. As a result:
- No message content, phone numbers, UPI IDs, QR code data, links, or screenshots are ever transmitted off your device.
- No data is sent to cloud servers, remote APIs, external databases, or third parties.
- Cloud backup is disabled (`android:allowBackup="false"`).

## 2. Information Processed & Stored Locally
All processing happens locally on your Android device:
- **Text, Links, Phone Numbers, UPI IDs & Local History:** Analyzed inputs (bounded to 5,000 characters for text, 2,048 for URL/UPI, and 100 for phone numbers) are processed locally on-device. Check results are stored **exclusively on your device** in a local SQLite database. The saved input preview (truncated to 500 characters) masks detected card numbers, PAN numbers, OTP/PIN/code digits, and Aadhaar numbers before saving; the serialized analysis result JSON is stored alongside it in the local database. History is automatically purged after **30 days** when new entries are saved, and you can delete all entries at any time via **History → Clear All History**.
- **"Mark as Scam" Local Flag:** You can flag a history entry locally as a scam for your own reference. This flag is stored only in your local database and is never uploaded or shared.
- **App Preferences:** Settings such as theme (System, Light, Dark), Dynamic Colors toggle, language (`en`, `hi`, `mr`, `bn`, `ta`, `te`, `kn`, `gu`, `pa`), Senior Friendly Mode, and onboarding completion are stored locally on your device using Android DataStore.
- **Clipboard Access:** Clipboard content is read **only** when you explicitly trigger a check (tapping **Paste Clipboard**, using the **Check clipboard** Quick Settings tile, or pasting text manually). Clipboard content is not monitored in the background.
- **Camera Usage (Optional):** The `CAMERA` permission is requested only at runtime when you choose to use the in-app UPI QR code scanner (powered by on-device CameraX and bundled Google ML Kit Barcode Scanning). Camera frames are processed in memory and immediately discarded. No photos or videos are recorded, saved, or uploaded.
- **Shared Screenshots & Text (OCR):** When you share an image or text to TrustCheck, or use the text selection action, it is processed on-device (using Google ML Kit Text Recognition, Latin script, for images) solely to extract text for scam signal analysis. Shared images are not copied into app storage or uploaded.
- **1930 Call Readout Sheet Inputs:** Details typed into the readout sheet (UTR/Transaction ID, amount, date/time, scammer UPI/phone) are held in screen memory only while the screen is open and are never saved to disk or transmitted.

## 3. Permissions We Do Not Request
TrustCheck does **not** request or use `INTERNET`, `ACCESS_NETWORK_STATE`, `READ_SMS`, `RECEIVE_SMS`, `SEND_SMS`, `READ_CALL_LOG`, `WRITE_CALL_LOG`, `READ_CONTACTS`, `SYSTEM_ALERT_WINDOW`, `BIND_ACCESSIBILITY_SERVICE`, location, microphone, or storage permissions.

## 4. Third-Party Services, Ads & Analytics
TrustCheck contains **zero** advertising SDKs, analytics trackers, crash-reporting services, authentication SDKs, or HTTP networking libraries. Build-time checks fail the build if common networking, analytics, ad, or crash-reporting dependencies appear on the runtime classpath.

The app uses only on-device libraries (AndroidX / Jetpack Compose / Material 3 / DataStore, CameraX, Google ML Kit Barcode Scanning, Google ML Kit Text Recognition, Kotlinx Serialization JSON, and the Android platform TextToSpeech engine).

## 5. External Links & User-Initiated Actions
TrustCheck never automatically opens links, places calls, sends emails, or launches UPI payment apps from analyzed content. External handoffs happen only when you tap an explicit button:
- **Call 1930:** Opens your device's dialer prefilled with `1930`.
- **Report Online (`cybercrime.gov.in`):** Opens `https://cybercrime.gov.in` in your default browser.
- **Send Feedback:** Opens your email client addressed to `manuscriptcode@gmail.com`.
- **Copy Evidence Pack / Share Warning Card:** Copies a structured summary to your clipboard or opens Android's share sheet with a warning card (without the raw message excerpt or personal account data).

Those external apps and websites operate under their own privacy policies.

## 6. Google Play Data Safety Summary
- **Data collected:** None
- **Data shared:** None
- **Account creation / sign-in:** No
- **Ads:** No
- **Deletion:** All data is local on-device. Use **History → Clear All History**, clear app storage, or uninstall the app.

## 7. Children's Privacy
TrustCheck does not collect personal information from anyone, including children. Because no data leaves the device, no personal information is gathered, stored externally, or shared.

## 8. Disclaimer
TrustCheck is an independent educational and safety awareness utility developed by Vivek Umrao. It is not affiliated with any government agency, bank, or law enforcement body. Analysis results indicate potential risk signals and cannot guarantee that an input is safe or legitimate.

## 9. Changes to This Policy
We may update this Privacy Policy from time to time. Any updates will be published on this page with a revised "Last updated" date.

## 10. Contact Us
If you have questions or concerns about this Privacy Policy, please contact:
`manuscriptcode@gmail.com`
