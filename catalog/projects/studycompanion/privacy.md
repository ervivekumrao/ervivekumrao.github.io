# Privacy Policy for Study Companion

*Last updated: December 29, 2026*

**Study Companion** (`study.companion`, version `0.0.7`, build `7`) is developed by Vivek Umrao. This policy explains how the app handles study materials, device permissions, and optional third-party AI services.

## 1. Local-First Data & Storage
- **No Account Required:** You can use Study Companion without creating an account or signing in.
- **Local Room Database:** Student profiles, scanned text, notes, flashcards, quiz history, Mistake Journal entries, and study streaks are stored locally on your device.
- **API Key Security:** Cloud AI API keys you enter are encrypted at rest using Android Keystore AES-256-GCM and excluded from Android cloud backups.
- **No Data Selling:** We do not sell, rent, or share your study materials or usage data for advertising or marketing.

## 2. AI Processing Modes & Third-Party Providers
Study Companion lets you choose how your text is processed:
- **Basic Offline Mode:** Zero downloads and zero network transmission.
- **On-Device AI Mode (TinyLlama 1.1B via MediaPipe):** Runs locally on your device. Model files are never downloaded silently — only when you explicitly tap Download in **AI Settings**.
- **Bring-Your-Own-Key (BYOK) Cloud AI Mode:** When you configure your own API key and invoke AI generation, only the prompt/study text needed for that request is sent directly from your device to the provider you selected (Google Gemini, OpenAI, Anthropic Claude, Groq, OpenRouter, DeepSeek, Mistral, your self-hosted Ollama / LM Studio server, or a custom OpenAI-compatible URL). Those providers process requests under their own privacy policies and terms.
- **Opt-In Web Research:** Disabled by default so scanned content never leaves your device unless you explicitly enable it.

## 3. Permissions & Purposes
- **Camera:** Used to scan textbook pages and handwritten notes (on-device ML Kit Text Recognition & PaddleOCR Lite TFLite) and QR codes.
- **Internet & Network State:** Used only when calling a configured BYOK cloud AI provider, enabling opt-in web research, or manually downloading an optional on-device AI model.
- **Notifications & Foreground Service (`dataSync`):** Used for study reminders, streak alerts, and reliable background generation tasks.

Note: Android Auto Backup is enabled on the application manifest (`android:allowBackup="true"`) with backup/extraction rules configured for app data; API keys encrypted with Android Keystore are excluded from cloud backups.

## 4. Export & Sharing
When you share a topic via QR code, PDF, Anki-compatible TSV, or Markdown, exported files are shared only when you initiate the action through Android's `FileProvider` and share sheet.

## 5. User Control & Deletion
- You can delete any profile, topic, or study set permanently from within the app.
- Clearing app storage in Android settings or uninstalling the app removes all locally stored data and API keys.

## 6. Children's Privacy
Study Companion does not knowingly collect personal information from children under 13 on any developer-operated server. All learning data stays on the device unless the user configures an external BYOK cloud AI provider.

## 7. Changes to This Policy
We may update this Privacy Policy from time to time. Updates will be reflected by the "Last updated" date above.

## 8. Contact Us
If you have questions regarding this privacy policy or data practices, please contact:
`manuscriptcode@gmail.com`
