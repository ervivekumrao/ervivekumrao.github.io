# Privacy Policy for TrustCheck

*Last updated: December 27, 2026*

**TrustCheck** ("we", "our", or "us") is an offline, privacy-first Android application developed by Vivek Umrao. This Privacy Policy explains how TrustCheck handles information when you use the app.

## 1. Offline by Design (Zero Internet Permission)
TrustCheck is built to operate **entirely offline**. The application explicitly removes `INTERNET` and `ACCESS_NETWORK_STATE` permissions at build time. As a result:
- No message content, phone numbers, UPI IDs, QR code data, links, or screenshots are ever transmitted off your device.
- No data is sent to cloud servers, remote APIs, external databases, or third parties.
- Device cloud backup is disabled (`android:allowBackup="false"`).

## 2. Information Processed & Stored Locally
All processing happens locally on your Android device:
- **Local Check History:** When you analyze text, links, phone numbers, UPI QR codes, or screenshots, the check results and snippets are stored **exclusively on your device** in a local SQLite database. Sensitive fields (such as 6-digit OTPs, 16-digit card numbers, PAN, and Aadhaar numbers) are masked prior to local history storage. Local history is automatically purged after 30 days and can be deleted at any time using the **Clear All History** button on the History screen.
- **App Preferences:** Settings such as theme, language, and Senior Friendly Mode are stored locally on your device using Android DataStore.
- **Clipboard Access:** Clipboard content is accessed only when you explicitly trigger a check (for example, tapping **Paste Clipboard**, using the **Check clipboard** Quick Settings tile, or pasting text manually). Clipboard text is analyzed on-device and never transmitted.
- **Camera Usage (Optional):** The `CAMERA` permission is requested only at runtime when you choose to use the in-app UPI QR code scanner (powered by on-device CameraX and Google ML Kit Barcode Scanning). Camera frames are processed in memory and immediately discarded. No photos or videos are recorded, saved, or uploaded.
- **Shared Screenshots & Text (OCR):** When you share an image or text to TrustCheck from another app, or use the text selection action, it is processed on-device (using Google ML Kit Text Recognition for images) solely to extract text for scam signal analysis. Shared images are not saved or uploaded.

## 3. Permissions We Do Not Request
TrustCheck does **not** request or use `INTERNET`, `ACCESS_NETWORK_STATE`, `READ_SMS`, `RECEIVE_SMS`, `SEND_SMS`, `READ_CALL_LOG`, `WRITE_CALL_LOG`, `READ_CONTACTS`, `SYSTEM_ALERT_WINDOW`, or `BIND_ACCESSIBILITY_SERVICE`.

## 4. Third-Party Services, Ads & Analytics
TrustCheck contains **zero** advertising SDKs, analytics trackers, crash-reporting services, or telemetry tools. We do not collect usage statistics, identifiers, or crash logs.

## 5. External Links & Helpline Actions
TrustCheck provides convenience buttons to open your device's native dialer for the National Cyber Crime Helpline (`1930`) or open `cybercrime.gov.in` in your browser. Those actions leave TrustCheck and are handled directly by your device's dialer or browser under their respective terms and privacy policies.

## 6. Children's Privacy
TrustCheck does not collect personal information from anyone, including children. Because no data leaves the device, no personal information is gathered, stored externally, or shared.

## 7. Disclaimer
TrustCheck is an independent educational and safety awareness utility. It is not affiliated with any government agency or law enforcement body. Analysis results indicate potential risk signals and cannot guarantee that an input is safe or legitimate.

## 8. Changes to This Policy
We may update this Privacy Policy from time to time. Any updates will be published on this page with a revised "Last updated" date.

## 9. Contact Us
If you have questions or concerns about this Privacy Policy, please contact:
`manuscriptcode@gmail.com`
