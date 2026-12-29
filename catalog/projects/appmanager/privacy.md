# Privacy Policy for App Manager

*Last updated: December 29, 2026*

**App Manager** (`com.my.admin.app`, version `2.3.6`, build `16`) is developed by Vivek Umrao. It is an offline enterprise-style system utility designed for local device management and policy enforcement.

## 1. Offline by Design (Zero Internet Permission)
App Manager does **not** request the `INTERNET` permission. All device management operations, installed-app listings, and policy settings are processed locally on your device.
- **Zero External Transmission:** Your list of installed apps, security configurations, and device identifiers are never transmitted to external servers.
- **No Ads or Tracking:** The app does not include analytics trackers, advertising SDKs, location tracking, or access to personal communications.

## 2. Permissions & Purposes
- **Device Administrator / Device Owner (`BIND_DEVICE_ADMIN`):** Component permission required to enforce local policies such as password rules, screen-lock timeouts, app hiding/suspension, and hardware restrictions.
- **Query All Packages (`QUERY_ALL_PACKAGES`):** Required to list installed applications so administrators can identify and manage (hide, suspend, or freeze) bloatware or unwanted apps.

## 3. Local Storage & Backups
All app settings and policy state are stored locally on the device. Standard Android Auto Backup is enabled on the manifest (`android:allowBackup="true"`).

## 4. User Control & Transparency
- You can undo applied restrictions or disable Device Owner / Device Administrator status cleanly from within the app Settings or Android system settings (when permitted by active device policies).
- Clearing app storage or uninstalling the app (once admin privileges are removed) deletes all local app data.

## 5. Changes to This Policy
We may update this Privacy Policy from time to time. Updates will be reflected by the "Last updated" date above.

## 6. Contact Us
If you have any questions regarding this privacy policy or the app's data practices, please contact us at:
`manuscriptcode@gmail.com`
