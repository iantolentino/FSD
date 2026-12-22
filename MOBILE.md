# Mobile and cross-platform

**Mobile development** = building apps for phones and tablets (iOS and Android). **Cross-platform** = one codebase that runs on both, using React Native (with Expo) or Flutter, instead of writing two separate native apps.
APIs, login and data are on the Backend page; general UI/UX is on the Frontend page. This page covers what's different on mobile.
Read each section, then test yourself with the review questions. Sources and what's new are at the bottom.

**Contents:** 1. What mobile and cross-platform cover · 2. Build order — first step to last · 3. Best practices (complete list) (A. Choosing an approach; B. App structure; C. Mobile UI; D. Data and offline; E. Device features and permissions; F. Performance; G. Testing mobile apps; H. Releasing) · 4. Security checks (Data on the device; Network; The app itself; Login and permissions) · 5. Review questions · Sources and what's new

---

## 1. What mobile and cross-platform cover

| Area | What it includes |
|------|------------------|
| Choosing an approach | Responsive web, PWA, React Native/Expo, Flutter, native (Swift, Kotlin) |
| App structure | Navigation, screens, state, project folders |
| Mobile UI | Platform guidelines, touch targets, safe areas, gestures, dark mode, accessibility |
| Data and offline | Calling APIs on slow networks, caching, offline mode, sync |
| Device features | Push notifications, camera, location, biometrics, deep links, permissions |
| Performance | Startup time, smooth scrolling, app size, battery |
| Release | Builds, signing, App Store and Google Play review, over-the-air updates, versions |
| Mobile security | Secure storage, certificate checks, reverse engineering, OWASP Mobile Top 10 |

---

## 2. Build order — first step to last

How to build a mobile app from idea to the stores.
The "Where to read" column tells you which section below explains how to do that step.

| Step | What you do | Done when | Where to read |
|------|-------------|-----------|---------------|
| 1. Choose approach | Decide web/PWA, React Native, Flutter or native | Choice and reason written | Choosing an approach (Section 3A) |
| 2. Set up project | Create the app (e.g., Expo), TypeScript, lint, folder structure, environments | App runs on a phone and a simulator | App structure (Section 3B) |
| 3. Navigation | Set up screens, tabs, stacks and deep links | All main screens reachable | App structure (Section 3B) |
| 4. Design | Follow iOS and Android guidelines; build shared components | Components work on both platforms, light and dark | Mobile UI (Section 3C) |
| 5. Login | Login with secure token storage, biometrics if needed | Tokens in secure storage; logout clears them | Security: Data on the device (Section 4) |
| 6. Data | API calls with caching, loading/error states, offline handling | App works on slow and no network | Data and offline (Section 3D) |
| 7. Device features | Push notifications, camera, location — ask permission at the right moment | Each permission asked only when needed | Device features and permissions (Section 3E) |
| 8. Performance | Check startup, scrolling, app size on a cheap Android phone | Smooth on low-end devices | Performance (Section 3F) |
| 9. Testing | Unit, component and E2E tests on real devices | Tests pass in CI | Testing mobile apps (Section 3G) |
| 10. Security review | Go through Section 4 | All checks pass | All security checks (Section 4) |
| 11. Store setup | Icons, screenshots, privacy labels, signing, test tracks | TestFlight and Play internal testing builds work | Releasing (Section 3H) |
| 12. Release | Staged rollout; monitor crashes; OTA updates for JS fixes | Crash-free rate watched | Releasing (Section 3H) |

**Common tools:** Expo (EAS Build, EAS Update), React Native, Expo Router · Flutter, Dart · Swift/SwiftUI, Kotlin/Jetpack Compose · TanStack Query · Maestro, Detox (E2E) · Firebase Cloud Messaging, APNs · Sentry, Crashlytics · TestFlight, Google Play Console

---

## 3. Best practices (complete list)

### A. Choosing an approach
| Option | Good for | Watch out for |
|--------|----------|---------------|
| **Responsive website** | Content and simple tools; no install needed | No app store presence; limited device features |
| **PWA (installable web app)** | Web apps people use often; offline support | iOS limits some features; less discoverable |
| **React Native + Expo** | Teams who know React/TypeScript; most business apps | Some native modules need extra setup |
| **Flutter** | Custom, highly designed UI; one look on all platforms | Dart language; app size |
| **Native (Swift / Kotlin)** | Heavy device use, top performance, platform-first features | Two codebases, two teams |

- For a React/TypeScript developer, **React Native with Expo** is the usual default. Expo is the framework React Native itself recommends.
- Share business logic and API types with the web app where possible.
- Start with a responsive website first if you're not sure people need an app.

### B. App structure
- Use a file-based router (Expo Router) or a standard navigation library; tabs + stacks are the common pattern.
- Support **deep links** (open a screen from a URL, email or notification) from the start.
- Keep screens thin: data fetching in hooks, business logic in plain functions.
- Separate config per environment (development, staging, production) with different API URLs and app IDs.
- Use TypeScript (or Dart's types) strictly.
- Handle the app going to the background and coming back (refresh data, re-check login).

### C. Mobile UI
- Follow the platform guidelines: **Apple Human Interface Guidelines** and **Material Design 3** (Android). Back buttons, tabs and gestures should feel native.
- Touch targets at least **44×44 points (iOS) / 48×48 dp (Android)**.
- Respect **safe areas** (notch, home indicator, status bar).
- Support dark mode and the user's text size settings (Dynamic Type / font scale).
- Keyboard handling: inputs stay visible above the keyboard; right keyboard type for each field.
- Show loading skeletons, empty states, errors with "Try again", and pull-to-refresh where it makes sense.
- Accessibility: labels for screen readers (VoiceOver, TalkBack), enough contrast, don't rely on color alone.
- Test on small and large phones and tablets, portrait and landscape if supported.

### D. Data and offline
- Assume the network is **slow or missing**. Show cached data first, then refresh.
- Use a data library (TanStack Query or similar) for caching, retries and refetching.
- Make write actions safe to retry (idempotency keys) — mobile requests often get cut off.
- For offline-first apps: store data locally (SQLite), queue changes, sync when back online, and decide how to handle conflicts.
- Paginate lists; never download everything.
- Compress images; upload large files in the background with progress.

### E. Device features and permissions
- Ask for a permission **at the moment it's needed**, with a short explanation first — never all at launch.
- Handle "denied" gracefully: the app still works, and explains how to enable it in settings.
- **Push notifications:** ask after the user sees value; let them choose types; don't spam. Store push tokens on the server per device and remove invalid ones.
- Location: ask for "while using" unless background location is truly needed.
- Use biometrics (Face ID, fingerprint) to unlock stored login, not as the only login.
- Universal Links (iOS) and App Links (Android) so your web links open in the app.

### F. Performance
- Test on a **cheap Android phone** — not just the latest iPhone.
- Fast startup: load only what the first screen needs; show the first screen quickly.
- Use virtualized lists (FlatList/FlashList, ListView.builder) for long lists.
- Keep animations on the UI/native thread; aim for 60 fps (or 120 on high-refresh screens).
- Resize and cache images; use modern formats.
- Watch app download size; remove unused libraries and assets.
- Avoid unnecessary background work — it drains the battery.

### G. Testing mobile apps
- Unit tests for logic; component tests for screens (React Native Testing Library / Flutter widget tests).
- E2E tests on real flows with **Maestro** or Detox (Flutter: integration_test).
- Test on real devices, not only simulators: different OS versions, screen sizes, slow network, airplane mode.
- Test permission denied, app killed and restored, notifications opening the right screen, and upgrade from the previous version.
- Beta test with TestFlight and Google Play internal/closed testing before release.

### H. Releasing
- Automate builds and signing in CI (Expo EAS or Fastlane). Keep signing keys in a secret manager — losing the Android upload key or Apple certificates blocks updates.
- Follow **semantic versioning** for the user-facing version; increase the build number on every build.
- Prepare store listings: icon, screenshots, description, **privacy labels** (App Store) and **Data safety form** (Google Play) — they must match what the app really collects.
- Read and follow App Store Review Guidelines and Google Play policies (payments for digital goods, account deletion inside the app, permissions).
- Use **staged rollouts** (e.g., 5% → 20% → 100%) and watch crash rates.
- **Over-the-air (OTA) updates** (EAS Update) can fix JavaScript/asset bugs without store review — but not native code, and must follow store rules.
- Support older app versions for a while; add a "please update" screen for versions you must stop supporting.
- Monitor crashes and errors (Sentry, Crashlytics); aim for 99%+ crash-free users.

---

## 4. Security checks

Based on the **OWASP Mobile Top 10 (2024)** and **OWASP MASVS**.

### Data on the device
- Tokens and secrets in **secure storage** (iOS Keychain, Android Keystore / EncryptedSharedPreferences, `expo-secure-store`) — never in plain AsyncStorage or files.
- Store as little personal data on the device as possible; clear it on logout.
- No sensitive data in logs, screenshots of the app switcher (hide sensitive screens), or the clipboard.

### Network
- HTTPS only; no exceptions for "just this server".
- Consider **certificate pinning** for high-risk apps (banking, health), with a plan to rotate pins.
- Never trust the app: every check that matters is repeated on the server.

### The app itself
- **No API secrets in the app** — anyone can unpack it. Use your backend as a proxy.
- Use obfuscation (R8/ProGuard on Android) for apps with valuable logic, knowing it only slows attackers.
- Detect rooted/jailbroken devices and use app attestation (App Attest, Play Integrity) for high-risk apps.
- Validate deep link parameters like any user input.
- Keep dependencies and native SDKs updated; review what third-party SDKs collect (they count in your privacy labels).

### Login and permissions
- Short-lived access tokens with refresh tokens; revoke on logout and password change.
- Biometric unlock protects the stored token, not a replacement for server-side auth.
- Request only the permissions you use; remove unused ones before release.
- Users can delete their account inside the app (required by both stores).

---

## 5. Review questions

<details><summary>1. When should you build a website or PWA instead of a mobile app?</summary>When content and simple tools are enough, and people don't need deep device features or a store presence. Start there if unsure.</details>
<details><summary>2. Why is Expo the usual default for React Native?</summary>It's the framework React Native recommends: routing, builds, updates and native modules handled for you.</details>
<details><summary>3. Where should tokens be stored on a phone?</summary>Secure storage: iOS Keychain or Android Keystore (e.g., expo-secure-store) — never plain AsyncStorage.</details>
<details><summary>4. When should the app ask for a permission?</summary>At the moment the feature needs it, with a short explanation first. Never all at launch.</details>
<details><summary>5. What are the minimum touch target sizes?</summary>44×44 points on iOS, 48×48 dp on Android.</details>
<details><summary>6. Why must you never put API secrets in a mobile app?</summary>Anyone can download and unpack the app and read them. Keep secrets on the backend.</details>
<details><summary>7. What can OTA updates change, and what can't they?</summary>They can update JavaScript and assets without store review; native code changes need a new store build.</details>
<details><summary>8. What is a staged rollout?</summary>Releasing to a small % of users first, watching crashes, then increasing.</details>
<details><summary>9. How should an app handle a bad network?</summary>Show cached data first, retry safely, queue writes, show clear offline states.</details>
<details><summary>10. What are Universal Links / App Links?</summary>Web links that open the matching screen in your app if it's installed, or the website if not.</details>
<details><summary>11. Why test on a cheap Android phone?</summary>Many users have them; performance problems show there first.</details>
<details><summary>12. What do the stores require about data and accounts?</summary>Accurate privacy labels / Data safety forms, and a way to delete your account inside the app.</details>

---

## Sources and what's new

| Source | Latest | What matters here |
|--------|--------|-------------------|
| [Expo — New Architecture](https://docs.expo.dev/guides/new-architecture) | SDK 55+ | React Native's New Architecture is always on; can't be turned off |
| [React Native 0.82](https://reactnative.dev/blog/2025/10/08/react-native-0.82) | Oct 2025 | First version running entirely on the New Architecture |
| [Flutter — Impeller](https://docs.flutter.dev/perf/impeller) | 2026 | Impeller is the default renderer; the old Skia option is being removed |
| [OWASP Mobile Top 10](https://owasp.org/www-project-mobile-top-10/) | 2024 | First update since 2016; #1 Improper Credential Usage, #2 Supply Chain Security |
| [OWASP MASVS](https://mas.owasp.org/MASVS/) | 2.1 (Jan 2024) | Mobile security requirements; pairs with the Top 10 |
| [Apple Human Interface Guidelines](https://developer.apple.com/design/human-interface-guidelines/) / [Material Design 3](https://m3.material.io/) | Current | Platform design rules |

More reading:
- [Flutter & Dart 2026 roadmap](https://flutter.dev/blog/flutter-darts-2026-roadmap)
- [Approov — How to use the 2024 OWASP Mobile Top 10 with MASVS](https://approov.io/info/how-to-use-the-2024-owasp-mobile-top-ten)
