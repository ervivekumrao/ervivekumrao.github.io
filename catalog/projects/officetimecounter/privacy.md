# Privacy Policy for Office Time Counter

*Last updated: December 29, 2026*

**Office Time Counter** (`office.time.counter`, version `3.0.3`, build `29`) is developed by Vivek Umrao. This policy explains how the app handles location data, notification access, local attendance records, and crash diagnostics.

## 1. Location Data Disclosure
Office Time Counter uses your device's location solely for optional automated attendance tracking:
- **Geofence Monitoring:** Fine, Coarse, and Background Location (`ACCESS_FINE_LOCATION`, `ACCESS_COARSE_LOCATION`, `ACCESS_BACKGROUND_LOCATION`) detect when you enter or exit your configured office geofence.
- **Local Processing:** Geofence transitions are processed locally on your device via the Android Geofencing API to record "In" and "Out" timestamps. Your real-time location and movement history are not transmitted to external servers.
- **Optional Feature:** Geofencing is optional; you can use manual logging and the Leave Planner without granting location permissions.

## 2. Notification Access
If you enable Notification Access, the Notification Listener Service checks notifications only from organization/companion package names you configure in Settings to trigger attendance logs. Notifications from other apps are ignored and not uploaded to any server.

## 3. Data Storage, Backup & Diagnostics
- **Local Room Database:** Attendance logs, targets, and leave entries are stored locally on your device.
- **Accountless Backup & Restore:** You can export and restore backup files to Google Drive or device storage using the Android share sheet (`FileProvider`) and system file picker. No account sign-in is required.
- **Android Auto Backup:** `android:allowBackup="true"` is enabled on the app manifest for standard Android backup behavior.
- **Firebase Crashlytics:** The app uses Firebase Crashlytics to record crash/exception diagnostics so stability issues can be diagnosed and fixed. (Note: Firestore notification uploads are not used in this version.)

## 4. Other Permissions
- **Notifications (`POST_NOTIFICATIONS`) & Exact Alarms (`SCHEDULE_EXACT_ALARM`, `USE_EXACT_ALARM`):** Used for attendance reminders and scheduled checks.
- **Boot Completed (`RECEIVE_BOOT_COMPLETED`):** Restores geofences and scheduled work after a device restart.
- **Internet / Network / Wi-Fi State:** Used for crash reporting (Firebase Crashlytics) and connectivity checks.

## 5. Your Controls & Data Deletion
- Revoke Location or Notification Access permissions at any time in Android System Settings.
- Delete attendance history directly within app settings, or clear app storage / uninstall the app to remove all locally stored records.

## 6. Changes to This Policy
We may update this Privacy Policy from time to time. Updates will be reflected by the "Last updated" date above.

## 7. Contact Us
If you have questions regarding this privacy policy or our data practices, please contact us at:
`manuscriptcode@gmail.com`
