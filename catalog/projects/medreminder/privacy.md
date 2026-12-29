# Privacy Policy for Med Reminder

*Last updated: December 29, 2026*

**Med Reminder** (`med.reminder`, version `0.0.7`, build `7`) is developed by Vivek Umrao. This policy explains how the app handles your medication schedules, device permissions, optional OpenFDA lookups, and Health Connect integration.

## 1. Local-First Health Data & Storage
- **Local Room Database:** Profiles, medication schedules, dosages, and adherence history are stored locally on your device.
- **No Marketing or Data Sales:** We do not sell your health data or share it with advertisers or data brokers.
- **Password-Encrypted Backups:** When you export a backup, profiles, medications, and adherence logs are encrypted using a password you choose before being written to the destination you select.
- **PDF & CSV Exports:** Adherence reports are generated locally and shared only when you initiate an export via Android's `FileProvider`.
- **Android Auto Backup:** `android:allowBackup="true"` is enabled on the app manifest with configured backup/extraction rules.

## 2. Optional Network & Third-Party Integrations
- **OpenFDA API Lookup (`INTERNET`):** When searching or enriching medication names (brand/generic details), the medication query string is sent to the public OpenFDA API. Personal profile names and adherence logs are not sent in lookup requests.
- **Health Connect:** On supported devices, Med Reminder integrates with Android Health Connect (`ACTION_SHOW_PERMISSIONS_RATIONALE` / `HEALTH_PERMISSIONS`) to read or sync only the health permissions you explicitly grant. You can manage or revoke access in Health Connect settings at any time.

## 3. Permissions & Purposes
- **Camera (`CAMERA`, optional):** Used for on-device medication label scanning via Google ML Kit Text Recognition. Camera frames are processed locally to extract text and are not uploaded.
- **Microphone (`RECORD_AUDIO`, optional):** Used only when you open the optional Voice Assistant feature.
- **Notifications (`POST_NOTIFICATIONS`), Exact Alarms (`SCHEDULE_EXACT_ALARM`, `USE_EXACT_ALARM`), Full-Screen Intent (`USE_FULL_SCREEN_INTENT`), Wake Lock, Vibrate & Boot Completed:** Used to deliver medication reminders on time (with Taken/Skip/Snooze actions) and reschedule alarms after device restarts.

## 4. User Control & Data Deletion
- Edit or permanently delete any medication, adherence log, or family profile at any time inside the app.
- Revoke Camera, Microphone, Notification, or Health Connect permissions anytime in Android system settings.
- Clear app storage or uninstall the app to remove all locally stored health records.

## 5. Medical Disclaimer
Med Reminder is a reminder utility only and does not provide medical advice, diagnosis, or treatment. Always follow your healthcare provider's instructions.

## 6. Changes to This Policy
We may update this Privacy Policy from time to time. Updates will be reflected by the "Last updated" date above.

## 7. Contact Us
If you have questions or suggestions regarding this privacy policy, please contact us at:
`manuscriptcode@gmail.com`
