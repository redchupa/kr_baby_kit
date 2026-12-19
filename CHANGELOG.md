# Changelog

All notable changes will be documented here.
Format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/);
versions follow [SemVer](https://semver.org/).

## [0.19.2] - 2026-12-19

### Changed

- **Plain device details**: the child's device now shows `Baby Kit` as manufacturer, `Child` as model and the integration's version as software version. It no longer carries sponsor details (HACS review); those stay in the README's sponsor section. The device keeps its identifier, so existing devices are updated in place at the next start — no new device, entities and automations unchanged.

## [0.19.1] - 2026-12-11

### Changed

- License changed to GNU AGPL-3.0 (HACS default catalog requires an OSI-approved license). See LICENSE-HISTORY.md.

## [0.19.0] - 2026-11-28

### Added

- **8-Language Global Localization (`frontend/i18n.js`, `translations/*.json`)**:
  - Added full UI and Home Assistant backend translations for **8 major languages**: Korean (`ko`), English (`en`), Japanese (`ja`), Simplified Chinese (`zh-Hans`), Spanish (`es`), French (`fr`), German (`de`), and Portuguese (`pt`).
  - Localized relative time labels (`fmtMinutesI18n`, `fmtAgoI18n`), LMS growth curve & 7-day care chart legends (`frontend/charts.js`), and Smart Nursery Automation section headers/buttons (`frontend/automations.js`).
- **Clickable Top-Bar Language Selector Dropdown (`frontend/panel.js`)**:
  - Replaced the binary `EN`/`한국어` toggle with a globe dropdown menu (`Auto (HA)` + 8 languages with active indicator and click-away dismissal) in the top bar, plus a 3-column language grid inside the Gear settings drawer (`Save` / `Cancel` staged draft flow).

## [0.18.1] - 2026-11-26

### Changed

- **Full English localization for Smart Nursery Automation YAML recipes (`frontend/automations.js`, `docs/examples/smart-nursery-automations.en.md`)**: When switched to English (`EN`), all automation recipe YAML comments (`# ...`), `alias`, `description`, virtual sensor names, TTS phrases, and notification messages now render and copy in natural English, accompanied by a dedicated English cookbook doc.
- **Explicit Save / Cancel flow in Settings drawer (`frontend/panel.js`)**: Clicking layouts, themes, card styles, mobile density, or section order inside the Gear drawer now stages changes in a draft (`_settingsDraft`) with a sticky bottom footer (`Reset`, `Cancel`, `Save`) so the dashboard layout only updates when you click **Save**.

## [0.18.0] - 2026-11-25

### Added

- **8 Distinct Layout Modes & Mobile 2/3/4-Column Dense Tile Control (`frontend/automations.js`, `frontend/panel.js`)**:
  - Expanded layout modes from 3 to **8 presets**: `2-Col Bento`, `3-Col Studio`, `4-Col Dense Matrix`, `Top KPI Cockpit`, `Magazine Split`, `Tabbed App Deck`, `Compact Board`, and `Single Feed`.
  - Added a **Mobile Tile Columns (`2-Col` / `3-Col Dense` / `4-Col Ultra`)** selector in the Gear drawer so phone screens can pack 3 or 4 vertical micro-tiles per row without scrolling.
- **Native Smart-Home Care Services & Last-Event Timestamp Sensors (`services.py`, `sensor.py`, `llm_api.py`)**:
  - Added `kr_baby_kit.log_care`, `kr_baby_kit.start_timer`, and `kr_baby_kit.stop_timer` services for Zigbee/Matter wireless buttons and motion automations.
  - Added `last_feeding_at`, `last_diaper_at`, and `last_sleep_at` `TIMESTAMP` sensors plus elapsed-time badges on the dashboard and `last_events` (`minutes_ago`) in the Assist `get_daily_care_summary` tool for voice queries ("분유 언제 먹었어?").
- **In-Panel Smart Nursery Automation Cookbook & Docs (`frontend/automations.js`, `docs/examples/smart-nursery-automations.md`)**:
  - Added 6 real-world Home Assistant parenting automation recipes (Follow-Me 5-min Baby Cam to occupied kitchen/bathroom when nursery counter is 0, 5-min motion-hold virtual sleep sensor, wireless formula-station button + TTS elapsed-time briefing, 2 AM 8% warm nursing light, fever 2h recheck alert, and D-7 vaccine reminder) with one-click YAML copy pre-filled with `child_id`.

## [0.17.1] - 2026-11-25

### Fixed

- **Typography & text-alignment overhaul (`frontend/panel.js`, `frontend/cards.js`, `frontend/themes.js`)**:
  - Fixed a CSS class collision where `.small { padding: 5px 10px; }` indented non-button text labels (`표준보육료`, `(만 1세반)`, KPI captions, schedule dates, and gauge summaries) relative to their numeric values.
  - Replaced row-stretching 2-column CSS Grid (`height: 100%`) with balanced 2-column vertical flex stacks (`.bento-columns` / `.bento-col`) so compact cards like Childcare Tuition hug their content cleanly without giant empty bottom space.
  - Updated Korean + Latin heading/body font stacks (`Pretendard`, `Apple SD Gothic Neo`, `Noto Sans KR`, `Malgun Gothic`) with `word-break: keep-all`, `tabular-nums`, and squircle Bubble card geometry (`20px` tile radius) so text never falls back to legacy serif or collides with pill arcs.

## [0.17.0] - 2026-11-25

### Security

- **Authenticated private photo storage & serving (`media_view.py`, `storage.py`)**: Moved uploaded child profile avatars and diary photos out of unauthenticated `<config>/www/kr_baby_kit_media/` into `<config>/.storage/kr_baby_kit_media/<child_id>/` and served them through an authenticated `HomeAssistantView` (`/api/kr_baby_kit/media/{child_id}/{filename}`, `requires_auth = True`) using short-lived signed URLs (`async_sign_path`). Existing legacy `/local/kr_baby_kit_media/...` URLs are transparently normalized and cleaned up on deletion.
- **Admin guard on child deletion (`websocket_api.py`)**: Enforced `@websocket_api.require_admin` on `kr_baby_kit/delete_child` so non-admin household accounts cannot accidentally wipe stored child records and photos.

### Added

- **Interactive LMS Growth Curve SVG Chart (`frontend/charts.js`, `growth.py`)**: Renders KDCA/WHO 3rd, 15th, 50th, 85th, and 97th percentile reference bands, a current-age vertical guide, and the child's recorded height/weight trajectory with a one-tap Height / Weight switcher.
- **7-Day Sleep & Feeding Care Trend Chart (`frontend/charts.js`, `coordinator.py`)**: Grouped 7-day SVG bar chart for daily sleep hours and feeding volume (`mL`).
- **5 Native Daily Care Home Assistant Sensors (`sensor.py`)**: Added `today_sleep_minutes`, `today_feeding_ml`, `today_diaper_count`, `last_temperature`, and `active_timers` (localized in EN/KO) plus the `get_daily_care_summary` Assist LLM tool (`llm_api.py`).

### Changed

- **Modal / Bottom-Sheet Care Logger & Draft Preservation (`frontend/panel.js`)**: Replaced the permanently-expanded inline care form on the main dashboard with clean tactile category launcher buttons that open a dedicated modal (or mobile bottom-sheet), balancing PC 2-column Bento card heights and preserving unsaved draft inputs (`_careDraft`, `_measureDraft`) across photo attachments, tab switches, and language toggles.
- **Eliminated duplicate entry reload on `kr_baby_kit/update_child`**: Relies on the registered config entry update listener with `async_block_till_done()` instead of triggering a second reload.

## [0.16.2] - 2026-11-25

### Changed

- Removed the `KR · KDCA` / `WHO` technical badge from the Hero child header card for a cleaner parent-facing look (the regional standard remains editable in Edit info).

## [0.16.1] - 2026-11-25

### Changed

- **New brand icon & logo**: Replaced the placeholder `brand/icon.png`, `brand/icon@2x.png`, and `brand/logo.png` with a new custom Baby Kit emblem.
- **Friendly intro copy**: Simplified the GitHub repository description, `README.md`, `README.en.md`, and `info.md` introductions to be warm and jargon-free for parents.

## [0.16.0] - 2026-11-25

### Changed

- **Balanced PC Bento + Mom-friendly Mobile Hero layout**:
  - New **Hero Baby Card** combining the child avatar, name, `D+days` lived badge, age/birthdate, quick edit, and integrated status chips bar.
  - Balanced 2-column full-height Bento grid on PC (`max-width: 1380px`, `align-items: stretch`) with all cards sized evenly by default — eliminating awkward wide whitespace on desktop while keeping the mobile bottom-tabbed layout sleek and warm.
  - Defaults to the warm `Nordic Nursery` + `Bubble Card` combination on first open (still customizable across 12 themes and 4 card styles in the Gear drawer).
  - Immunization/checkup schedule shows the next 5 items by default with a `Show all` toggle so the dashboard stays crisp and uncluttered.

## [0.15.1] - 2026-11-25

### Added

- **One-click language toggle (`EN` / `한국어`) in the `Baby Kit` top bar** and a `Display language` (`Auto (HA)` / `한국어` / `English`) selector inside the Gear drawer. Switching translates the entire panel immediately — including vaccine/checkup names, growth summaries, card style descriptions, and footer disclaimer/attribution.

## [0.15.0] - 2026-11-25

### Changed

- **Global rename to `Baby Kit`**: Updated the integration display name in `manifest.json`, `hacs.json`, `README.md`, `README.en.md`, and `info.md` from `Korean Baby Kit` to `Baby Kit` (internal domain `kr_baby_kit` unchanged for seamless upgrades).
- **Mobile-first UX overhaul**:
  - Added a fixed bottom navigation bar on mobile screens (`All`, `Care`, `Growth`, `Diary`, `Schedule`) with `env(safe-area-inset-bottom)` support.
  - Horizontal single-row scrollable chips, child pills, quick-log pills, and tabs on narrow screens so nothing wraps into cluttered rows.
  - 16px mobile inputs (prevents iOS Safari auto-zoom), 44px touch targets, and responsive Bubble/Template card radii so multi-line text never clips on phones.

## [0.14.0] - 2026-11-25

### Added

- **4 selectable card styles (`frontend/cards.js`)**: Switch between **Bubble Card** (pill capsules with circular icon wells & sub-buttons), **Template Card** (Mushroom-style icon badges & status chips), **Bento Pro** (large KPI typography & visual gauges), and **Classic** right from the Gear drawer.
- **Top Status Chips Bar**: Glanceable Mushroom-style chips showing next vaccine/checkup D-day (or open-window alerts), today's sleep & feeding summary, and growth concern status.
- **Visual LMS Percentile Gauges & Growth Trend Sparklines**: 0–100% horizontal percentile meters with 5–95% safe band highlighting and SVG height/weight trend sparklines.
- **One-Tap Quick Action Bubbles** (`+ Wet`, `+ Solid`, `+ Formula 140ml`, `+ Tummy 10m`) and a **Horizontal Photo Gallery Strip** in the timeline.
- **Per-card width control (`Full` / `1/2`)** in 2-column Bento layout mode via the Gear drawer.

## [0.13.0] - 2026-11-25

### Added

- **Photo attachments & child profile avatar**: Upload a profile photo for each child and attach compressed photos to daily activity logs or milestone notes. Photos are stored locally under `<config>/www/kr_baby_kit_media/<child_id>/` and deleted automatically when an entry or child is removed. Includes tap-to-enlarge lightbox viewing.
- **Baby Buddy–inspired daily care tracking & live timers**:
  - Live persistent stopwatches for **Sleep**, **Feeding**, **Tummy time**, and **Pumping** (stopping a timer automatically saves a log with elapsed minutes).
  - Quick logging for **Sleep**, **Feeding** (breast/bottle/formula/solid, ml, min), **Diaper** (wet/solid/both), **Tummy time**, **Pumping**, **Temperature (°C)**, and **Notes & Photos**.
  - **Today's Summary** strip showing daily sleep total, feeding count/ml, diaper counts, tummy time, and latest temperature.
  - **Filterable Timeline & Photo Diary** (`All`, `Photos`, or by category) with entry deletion.
- Added `Daily Care & Timers` and `Timeline & Photo Diary` to the Gear customization drawer (visibility toggles & section reordering).

## [0.12.0] - 2026-11-25

### Added

- **12 distinct sidebar panel themes** (`frontend/themes.js`): `HA Native`, `Nordic Nursery`, `Paper Journal`, `Aurora Glass`, `Midnight Studio`, `Bento Pop`, `Pediatric Chart`, `Botanical Linen`, `Pastel Cloud`, `Retro Terminal`, `Warm Terracotta`, and `Tokyo Minimal` — each varying layout geometry, typography, surface texture, borders, and elevation.
- **Gear customization drawer**: Click the gear icon in the `Baby Kit` top bar to switch themes with live visual swatches, choose layout mode (`Single column`, `2-column bento`, `Compact`), toggle individual sections on/off, reorder cards, pick the default schedule tab, or reset to defaults (persisted per device in `localStorage`).

## [0.11.1] - 2026-11-25

### Fixed

- **Growth concern binary sensors no longer show `unavailable` before the first measurement**: `head_concern`, `bmi_concern`, and `weight_for_length_concern` now stay available (`off` / "No concern signal") with a clear note in `summary_ko` / `summary_en` until measurements are recorded.

### Changed

- **Sidebar title**: Always displays `Baby Kit` in the Home Assistant sidebar for consistency across both Korean and international users.

## [0.11.0] - 2026-11-25

### Added

- **Home Assistant sidebar panel (`영유아 키트` / `Baby Kit`)**: View child overview, percentiles, and schedules directly from the HA sidebar; edit child name, birthdate, sex, and regional profile; add or delete children; record measurements; and toggle vaccine/checkup completion marks.
- **WebSocket API**: Added `kr_baby_kit/get_overview`, `kr_baby_kit/add_child`, `kr_baby_kit/update_child`, and `kr_baby_kit/delete_child` commands for the sidebar panel.
- **Default birthdate**: Pre-fills `2024-07-01` in both the Config Flow and the sidebar "Add child" dialog.

## [0.10.3] - 2026-11-25

### Added

- **Default age-median values on measurement number inputs**: Before any measurement is recorded, the height, weight, and head circumference `number` entities now display the age- and sex-specific 50th-percentile LMS median from the active growth chart (KDCA or WHO) instead of `unknown`, with `is_default_median: true` in their attributes. Once a real measurement is recorded, the recorded value is shown and `is_default_median` becomes `false`.

## [0.10.2] - 2026-11-25

### Changed

- Localized the Config Flow / Options Flow dropdown options (`child_sex` and `profile`) via Home Assistant selector `translation_key` so English Home Assistant users see pure English options (`Male`/`Female`, `International (WHO Growth Standards)`, `South Korea (KDCA, NIP, Childcare Tuition)`) and Korean users see pure Korean options.

## [0.10.1] - 2026-11-25

### Fixed

- Replaced leftover `your-github-username` placeholder in `manifest.json` (`codeowners`, `documentation`, `issue_tracker`) and installation docs with `redchupa` so Home Assistant displays the real maintainer handle and links.

## [0.10.0] - 2026-11-25

### Added

- **International (`global`) regional profile**: Choose between South Korea (`kr`: KDCA 2017, NIP, NHIS, MOE tuition) and International (`global`: WHO Child Growth Standards 2006 for 0-5y & WHO Growth Reference 2007 for 5-19y, WHO routine immunization reference, and general pediatric/dental well-child milestones) during child registration or later in Options Flow.
- **Full Home Assistant entity localization**: All sensors, binary sensors, calendars, and number entities now use `translation_key` (`strings.json`, `translations/en.json`, `translations/ko.json`), so English Home Assistant instances see English entity names, states, summaries (`summary_en`), and calendar events while Korean instances keep the exact existing Korean names.
- **Separate English README (`README.en.md`)**: Linked from the top of `README.md`, with both READMEs rewritten in a clean, straightforward style without decorative emojis.
- New unit test suite `tests/test_international.py` covering WHO LMS medians, global schedule projections, English summaries, and translation key parity.

### Changed

- **Local timezone support**: Coordinator date calculations, midnight refreshes, number inputs, services, and timestamp sensors now use Home Assistant's configured local time zone (`dt_util`) instead of hardcoded `Asia/Seoul`.
- **Childcare tuition sensors**: Only created for the South Korea (`kr`) profile (and omitted from the Assist LLM API for `global` profiles).
- **HACS discovery**: Removed `"country": ["KR"]` restriction from `hacs.json` so international HACS users can discover and install the integration.

## [0.9.2] - 2026-11-10

### Changed

- **Passed windows are simply "기간 지남" — no more ⚠️ warnings.** Marking every dose done was too much work in practice, so a window that has ended without a completion mark now gets status `past` (was `missed` / `past_before_tracking`), shows in the calendar without a ⚠️ prefix with "기간 지남" in the description, and is listed under `past_windows` (was `missed_without_mark`) in the `get_completed_events` LLM tool. `mark_event_done` still works for parents who want ✅ history. The v0.9.1 registration-date distinction is removed along with it.
- Example automation "놓친 접종·검진 점검" removed (the concept no longer exists).

## [0.9.1] - 2026-11-09

Quality fixes found while verifying v0.9.0 on a test Home Assistant.

### Fixed

- **Daycare tuition used the wrong age class.** 보육료 지원 연령반 is decided by **birth year**, not months of age: in year Y, 만 0세반 = born on/after (Y-1)-01-01, 만 1세반 = born in Y-2, … 만 5세반 = born in Y-6, 만 6세반 (취학유예) = born in Y-7 (「2026년도 보육사업안내」 연령 산정 기준). The integration counted months, so e.g. a child born in Aug 2023 showed 만 3세반 (280,000원) in Nov 2026 instead of 만 2세반 (426,000원). New `age_class_for_birthdate` / `tuition_for_birthdate`; tuition sensors gain an `age_class_basis` attribute.
- **Windows that ended before the child was registered are no longer flagged ⚠️ missed.** A newborn registered on day 2 immediately showed ⚠️ for 출생 직후 B형간염 1차 (and every earlier dose for an older child). Such events now have status `past_before_tracking`, appear without the ⚠️ prefix, and explain that they can still be marked done. Only windows that closed after registration count as missed.
- Extreme percentiles read "또래 상위 **0.1% 미만**" instead of the odd "상위 0.0%".

## [0.9.0] - 2026-11-09

### Added

- **영유아 구강검진 4회** (NHIS: 18~29 · 30~41 · 42~53 · 54~65개월) — new `sensor.<child>_일정_다음_구강검진`, `binary_sensor.<child>_일정_이번_달_구강검진`, `calendar.<child>_캘린더_구강검진`, and the `get_next_oral_checkup` LLM tool. Each checkup now carries its 검진 항목 (`items_ko`) and the official window text (`window_note_ko`). Source: 국민건강보험공단 건강검진정보 via 국립재활원 정보포털.
- **Completion tracking** — `kr_baby_kit.mark_event_done` / `unmark_event_done` (one or many `event_id`s, optional date). Completed doses/checkups drop out of the next-event sensors and the "이번 달" binary sensors; calendars keep them with a ✅ prefix and flag passed windows without a mark with ⚠️. New `get_completed_events` LLM tool.
- `kr_baby_kit.get_schedule` (response only) — every vaccine/checkup/oral-checkup window with `event_id` and status `done/open/upcoming/missed`.
- Next-event sensors expose `event_id` and `open_event_ids` (every window open today, e.g. the whole 2-month bundle) for one-tap completion scripts.
- **Options flow** (통합 → 구성) to edit name, birthdate, and sex. `child_id` is kept, so records and completion marks survive; the entry reloads and recomputes everything.
- `kr_baby_kit.delete_measurement` (whole record or selected fields) and `kr_baby_kit.get_measurements` (response only, optional date range).
- Deleting a child entry now deletes that child's records and completion marks.
- `record_measurement` `date` is optional (defaults to today, Asia/Seoul) and rejects future dates and dates before the birthdate.

### Changed

- **Clearer entity names and states** (entity_ids unchanged, so automations keep working). Names now say what the value means and start with the category so they group when sorted: `예방접종_…`, `건강검진_…`, `구강검진_…`, `보육료_월_…`, `키_또래_중_상위_몇_퍼센트`, `월령_태어난_지_몇_개월`, `키_기록하기_오늘_날짜로`, `…_전체_일정_캘린더`. Binary sensors and calendars show readable states via entity translations instead of 켜짐/꺼짐: "이번 달 접종 있음/없음", "주의 필요/주의 신호 없음", "지금 기간 중인 일정 있음/없음".
- **Next-event vs. deadline split**: `…_다음_일정_시작일` (existing `next_*` entities) now only shows a window that has not opened yet, so it never displays a past date. New `…_지금_맞을_수_있는_마감일` / `…_지금_받을_수_있는_마감일` sensors (`*_open_deadline`) show the last day of the window(s) open right now, with per-event `open_events` (deadline, days_left).
- **Refresh cadence** 6 h → 1 h, plus a refresh right after every Asia/Seoul midnight so 월령 and "이번 달" state flip at the day boundary. Service calls and number inputs refresh immediately instead of through the ~10 s debouncer.
- **Checkup windows are inclusive month-of-age ranges**: "생후 4~6개월" now ends the day before 7 months (previously the day the child turned 6 months, about a month short). 1차 검진 uses exact days (14~35일). Whole-month offsets use calendar months instead of 30.4375-day averages.
- **Influenza** is projected per season (10/1 ~ 4/30, `IIV_<year>`) instead of one 13-year window that would otherwise sit at the top of the next-vaccine sensor forever.
- **NIP data synced 2026-11-09**: HPV extended to 12-year-old boys (2014년생~, from 2026-05-06) and moved to 만 12세; influenza 6개월~만 13세; Hib/PCV 4차 12~15개월; HepA 1차 12~23개월; DTaP 5·IPV 4·MMR 2 until the 7th birthday (만 4~6세); IJEV 4차 만 6세, 5차 만 12세.
- Calendars show the full schedule (past windows included) as all-day events with a stable `uid`.
- Minimum Home Assistant raised to **2024.11** (coordinator `config_entry` argument, modern `OptionsFlow`).
- Docs no longer claim encrypted storage: records live in HA's `.storage/` as plain JSON, same as other integrations.

### Fixed

- **Percentiles were computed at the child's current age, not the age at measurement.** An old record kept sliding toward the bottom of the chart as the child grew. Height/weight/head/BMI/weight-for-length now use the measurement date (`age_months_at_measurement` attribute added).
- **Next-vaccine sensor picked the first open dose in JSON order** (BCG, HepB, DTaP …) rather than the chronologically next one. Upcoming lists are now sorted by window start.
- **Lost updates on quick successive inputs**: each storage call built a new `Store` with no lock, so setting height and weight back-to-back could drop one value. One cached store per key plus an `asyncio.Lock` now serialise writes.
- **Entry reload failed on HA versions whose `llm.async_register_api` returns `None`** ("API … is already registered"), which broke reloading and the new options flow. A fallback unregister is installed.
- Number inputs out of range now raise a clean `ServiceValidationError` instead of an unhandled `ValueError`.
- Found while verifying on a live Home Assistant 2026.11:
  - `binary_sensor.<child>_bmi_concern` went unavailable for a child now over 24 months whose last measurement was before 24 months; the under-24 advisory now follows the age at measurement (`bmi_age_months`).
  - Next-event sensors showed `unknown` when the next window was more than a year away (a newborn's first oral checkup at 18 months); the 365-day horizon is gone.
  - Single-dose vaccines (BCG, 수두, Tdap) no longer get a "(1차)" suffix in calendars.
  - Percentile sensors expose `age_months_at_measurement`.
- Concern / tuition entities respect coordinator availability (they used to stay "available" when the coordinator failed).
- CI: `test_validation.py` is part of the unit job; the integration job installs conversation deps pinned from HA's own manifests, so the integration suite actually runs (it was always skipped before).

## [0.8.9] - 2026-05-14

### Fixed

- **Blocking-IO warnings on setup.** Home Assistant 2024+ flags synchronous file reads inside the event loop. The coordinator was loading four bundled JSON tables (`growth_chart_kr.json`, `nip_schedule.json`, `health_checkup_schedule.json`, `care_tuition_kr.json`) with plain `open()` calls in `__init__` and on every refresh, producing four `Detected blocking call to open` warnings per child entry.

  Now all four files are pre-loaded once via `hass.async_add_executor_job` in `async_setup_entry` and handed to the coordinator as plain dicts, so update cycles stay pure-CPU. The sync `load_*` / `from_default` helpers remain for tests.

No schema, entity, or behavior changes — only the I/O path moved.

## [0.8.8] - 2026-05-13

### Removed

- **License badge removed from the README** for good. Two prior attempts didn't stick in the HACS UI:
  - v0.8.5 dropped the shields.io URL (broken by adblock-style filters)
  - v0.8.6 self-hosted as SVG (broken by `raw.githubusercontent.com`'s `CSP: sandbox` header)
  - v0.8.7 self-hosted as PNG (still broken for the reporting user — likely a stale HACS-side cache that re-fetch / redownload didn't clear)

  HACS's own README rendering has well-documented image-handling quirks ([hacs/integration#4787 — "Relative image paths in README are stripped out"](https://github.com/hacs/integration/issues/4787), [hacs/integration#3362 — "Validation images failed"](https://github.com/hacs/integration/issues/3362), [catppuccin/home-assistant#52 — README images don't display in HACS](https://github.com/catppuccin/home-assistant/issues/52)) that the HACS team has marked as "not planned". After three rounds of trying to make the License badge render reliably in HACS UI, removing it is the pragmatic outcome.

- The license information stays in [the LICENSE file](LICENSE) and in the **📜 라이선스** section near the bottom of the README — both with stable text links, no images.

- `images/license-badge.png` and `images/license-badge.svg` artefacts are also no longer needed; they're left in the repo for now as cheap historical evidence rather than re-rewriting git history.

No code, schema, or behavior changes.

## [0.8.7] - 2026-05-13

### Docs only

**Real root cause of the broken License badge found.** GitHub's `raw.githubusercontent.com` adds a `Content-Security-Policy: default-src 'none'; ... sandbox` response header for any `*.svg` it serves. Some HACS frontend environments respect that sandboxing and refuse to render the inline image; PNG responses don't carry the header so they always render.

The Toss/PayPal donation PNGs were working fine for that reason all along. v0.8.6's self-hosted License *SVG* hit the same sandbox the original shields.io SVG did.

v0.8.7 switches the badge file to PNG, and self-hosts the HACS-Custom badge the same way as belt-and-braces (both are static — they don't need to be dynamic):

- **Replaced**: `images/license-badge.svg` → `images/license-badge.png` (1434 bytes, 82×20 RGBA)
- **New**: `images/hacs-custom-badge.png` (2087 bytes) so the HACS badge stops depending on shields.io at all
- README badge URLs updated accordingly

Validate / Tests / Release badges keep their original sources — they're dynamic (auto-refresh on each push / release) and Validate / Tests are served from `github.com` which doesn't apply the SVG sandbox.

No code, schema, or behavior changes.

## [0.8.6] - 2026-05-13

### Docs only

License badge restored, self-hosted this time. The shields.io URL was being blocked by adblock-style content filters in some HACS environments (any URL matching `*license*` is a common ad-list pattern). Downloading the SVG once and serving it from `images/license-badge.svg` sidesteps the filter — the badge is now plain `raw.githubusercontent.com` content like the donation QR images, which work fine in the same environments.

- New: `images/license-badge.svg` (1087 bytes, MIT, blue) — exact byte-for-byte copy of the shields.io output, served from this repo
- README badge URL updated to the self-hosted path

No code, schema, or behavior changes. The other four badges (Validate, Tests, HACS-Custom, Release) keep using their original sources; they were never reported broken and stay dynamic so they update themselves.

## [0.8.5] - 2026-05-13

### Docs only

A release-tag bump so HACS picks up the fresh README. v0.8.4 already landed two important README edits on `main` (License badge removed, entity-name listing synced to underscore-only form) but HACS users were still seeing the v0.8.4 tag's README, where the badge URL was still present and triggering content-filter blocks in some environments.

- README License badge (`shields.io/badge/License-MIT-blue.svg`) removed — frequently caught by adblock lists matching `*license*` path patterns. License information stays in the dedicated section at the bottom of the README.
- "등록 후 대시보드에서 보이는 것들" section reflects the v0.8.4 underscore-only friendly-name form (`키_입력`, `백분위_키_1퍼센트는_가장_큼`, `양극단_주의_BMI`, …).

No code or schema changes. unique_id, sensor values, attribute payloads, on-disk records all unchanged from v0.8.4.

## [0.8.4] - 2026-05-13

### Changed (friendly-name only)

All entity friendly names follow a single typographic rule: **no separator dots, no parentheses, no spaces** — every gap is an underscore. Symbols inside the previous parenthesized hints (`%`, `=`) are spelled out in Korean (`퍼센트`, `는`).

| Before | After |
|---|---|
| `백분위 · 키 (1%=가장 큼)` | `백분위_키_1퍼센트는_가장_큼` |
| `백분위 · 몸무게 (1%=가장 무거움)` | `백분위_몸무게_1퍼센트는_가장_무거움` |
| `정보 · 월령 (개월 수)` | `정보_월령_개월_수` |
| `정보 · BMI 수치` | `정보_BMI_수치` |
| `일정 · 다음 예방접종` | `일정_다음_예방접종` |
| `일정 · 다음 검진` | `일정_다음_검진` |
| `일정 · 이번 달 예방접종` | `일정_이번_달_예방접종` |
| `일정 · 이번 달 검진` | `일정_이번_달_검진` |
| `보육료 · 표준` / `· 정부지원금` / `· 본인부담금` | `보육료_표준` / `보육료_정부지원금` / `보육료_본인부담금` |
| `캘린더 · 예방접종` / `· 검진` | `캘린더_예방접종` / `캘린더_검진` |
| `키 입력` / `몸무게 입력` / `머리둘레 입력` | `키_입력` / `몸무게_입력` / `머리둘레_입력` |
| `머리둘레 양극단 주의` | `양극단_주의_머리둘레` |
| `BMI 양극단 주의` | `양극단_주의_BMI` |
| `신장별 몸무게 양극단 주의` | `양극단_주의_신장별_몸무게` |

### Note

The 양극단_주의 entities now share a common prefix (`양극단_주의_`) so they group together when the dashboard sorts by name. `unique_id`, sensor values, attributes, and on-disk records are unchanged — only the displayed names update.

## [0.8.3] - 2026-05-13

### Fixed

- **`binary_sensor.<child>_bmi_concern` no longer shows "unavailable" for children under 24 months.** KDCA's BMI percentile table starts at 24 months, so for younger children there is no statistical percentile to compare — but previously the entity went "unavailable", leaving parents unsure whether something was misconfigured. Now the entity stays available with `state=off` and the `summary_ko` attribute explains the situation and points to `binary_sensor.<child>_weight_for_length_concern` (which *is* defined under 24 months).
- `_ConcernSensor.available` widened: an entity is available when either a real percentile is present or there's a `summary_ko` advisory to surface. The head circumference and weight-for-length concern sensors are unaffected (they keep their original `percentile present` availability rule because no analogous advisory case exists for them).

### Note

For a child currently around 17 months old, the dashboard will now show:

- `BMI 양극단 주의`: `off`, with `summary_ko` = "만 24개월 미만 — BMI 백분위는 KDCA 기준상 만 2세부터 적용됩니다. 같은 자녀의 '신장별 몸무게 양극단 주의' binary_sensor 를 함께 확인하세요."
- `신장별 몸무게 양극단 주의`: `off` / `on` based on the actual weight-for-length percentile (this entity is the one that matters under 24 months).

`unique_id`, sensor values, and on-disk records are unchanged.

## [0.8.2] - 2026-05-13

### Added — three-layer input validation

A new `validation.py` module centralises measurement-input checking. Every path now routes through `validate_measurement(kind, value)` so a bad number can't sneak in via one entry point and trash the downstream percentile / BMI / weight-for-length math.

Inputs rejected with a Korean error message in the HA UI:

| Bad input | Behaviour |
|---|---|
| 빈 값 / `None` | `"키 값이 비어 있습니다."` |
| 문자열 `"abc"`, `"!!"`, `"1,2"`, `""` | `"키 값을 숫자로 읽지 못했습니다: 'abc'"` |
| `True` / `False` (booleans coerce silently to 1.0/0.0 in plain `float()`) | `"키 값은 숫자여야 합니다 (참/거짓 X)."` |
| `NaN` | `"몸무게 값이 NaN 입니다."` |
| `±Infinity` | `"몸무게 값이 무한대입니다."` |
| Out-of-range (e.g. weight=150, height=-5) | `"키 값이 허용 범위를 벗어났습니다: -5.0 cm (허용: 30.0–200.0 cm)."` |
| Out-of-range measurement date | `"측정일 형식이 올바르지 않습니다 (YYYY-MM-DD): 'not-a-date'"` |

Plausibility ranges (chosen wider than the KDCA 0–228 month chart itself so a slightly off entry still stores; clearly-mistyped values like weight in grams are caught up front):

| 항목 | 최소 | 최대 |
|---|---|---|
| 키 | 30.0 cm | 200.0 cm |
| 몸무게 | 1.0 kg | 100.0 kg |
| 머리둘레 | 25.0 cm | 65.0 cm |

### Where the three layers live

1. **`record_measurement` service** — `_bounded_float()` schema fragment validates type, NaN/Inf, and range up front so the service-call response carries a clean voluptuous error.
2. **Dashboard `number` entity** — HA's native `min`/`max`/`step` already constrain the slider; no behavioural change here.
3. **`storage.async_append_measurement`** — re-runs `validate_measurement()` regardless of how the value arrived (last line of defence).

### Tests

- New `tests/test_validation.py` covers every rejection class (37 assertions) and pins the public bounds.
- `tests/test_storage.py` adds four scenarios proving out-of-range / negative / non-numeric / NaN values are rejected at the storage layer, not just at the schema.

`unique_id`, sensor values, and on-disk records are unchanged.

## [0.8.1] - 2026-05-13

### Fixed (data correctness)

- **영유아 건강검진 표준 일정 7회 → 8회.** 보건복지부가 2021-01-01부터 생후 14~35일 초기 검진을 정식 도입했는데 그동안 본 통합은 그 검진을 빠뜨리고 있었습니다. v0.8.1부터는:
  - 1차 (신규): 생후 14~35일 — `window_min_month: 0.46`, `window_max_month: 1.15`
  - 2차: 4~6개월 (기존 1차)
  - 3차: 9~12개월 (기존 2차)
  - 4차: 18~24개월 (기존 3차)
  - 5차: 30~36개월 (기존 4차)
  - 6차: 42~48개월 (기존 5차)
  - 7차: 54~60개월 (기존 6차)
  - 8차: 66~71개월 (기존 7차)
- `name_ko` 표기가 모두 한 번씩 밀려납니다 (1차→2차, 2차→3차, …). 자녀가 이미 영유아 검진을 받고 있던 사용자는 통합이 노출하는 차수 이름이 달라진 것을 보게 됩니다 (의료기관·국민건강보험공단 시스템과 동일한 차수가 됩니다).
- `data/health_checkup_schedule.json` 스키마 버전 2.

### Docs

- `docs/data-sources.md` §3 — 8회 표만 표시 + 2021-01-01 시행 보건복지부 보도자료 URL 추가.
- README · info.md · PLAN.md — 모두 7회 → 8회 정정.

### Other data verified accurate (2026-05 spot-check)

- KDCA 2017 소아청소년 성장도표: 현재 공식 표준 (2027년 갱신본 개발 중 — 발표 시 다시 갱신 예정).
- KDCA NIP 표준 예방접종 일정: 2025-01-20 sync 시점 이후 코어 일정 변경 없음 (인플루엔자 절기 변경분은 자동 적용).
- 비만/저체중 임계: 학회 기준 < 5 / 5–85 정상 / 85–95 과체중 / ≥ 95 비만 — 본 통합의 5/95 양극단 알림은 보수적으로 안전 (과체중 단계는 `*_concern` attribute의 `summary_ko` 부연으로 안내).
- BMI 적용 연령: 만 24개월 이상에만 BMI 백분위, 미만은 신장별 체중 — KDCA 권고와 일치.

## [0.8.0] - 2026-05-13

### Removed (BREAKING)

- `sensor.<child>_head_percentile`, `sensor.<child>_bmi_percentile`, and `sensor.<child>_weight_for_length_percentile` are gone. Bi-directional metrics never fit a `%`-unit single-direction sensor — a "50%" reading reads like "half-full" to most users, and the v0.7.x parenthesized hints ("50%=정상") couldn't undo that.

### Added — `binary_sensor.<child>_*_concern`

Three new `device_class: problem` binary sensors take their place:

- `binary_sensor.<child>_head_concern` ("머리둘레 양극단 주의")
- `binary_sensor.<child>_bmi_concern` ("BMI 양극단 주의")
- `binary_sensor.<child>_weight_for_length_concern` ("신장별 몸무게 양극단 주의")

Each is `on` when the KDCA statistical percentile is below 5 or above 95. Attributes carry the raw data so dashboards / automations can drill in:

| Attribute | Value |
|---|---|
| `statistical_percentile` | KDCA percentile (0–100) |
| `level` | `low` / `high` / `null` |
| `summary_ko` | one-line Korean readout |
| `value` | the underlying measurement (BMI float for `_bmi_concern`, `{length_cm,weight_kg,band}` dict for `_weight_for_length_concern`, etc.) |
| `measured_at` | ISO date of the measurement |

`sensor.<child>_bmi_raw` (정보 · BMI 수치) is kept — it still surfaces the raw BMI value and exposes percentile + summary on its own attributes for templates that liked that shape.

### Automation example impact

- Example #4 (BMI 양극단 알림) rewritten as a `state` trigger on `binary_sensor.<child>_bmi_concern` going `on` — much simpler than the previous dual `numeric_state` form.

### Why

User feedback: "50이라는 값이 정상이면 센서의 값을 %로 표시하면 안된다." Correct — for bi-directional metrics the value the dashboard should expose is "안 좋아? 좋아?", not a number whose meaning depends on which side of the median you're on. The percentile is still useful for clinicians, but it lives on an attribute, not on the entity state.

### Height / weight percentiles unchanged

`sensor.<child>_height_percentile`, `sensor.<child>_weight_percentile` keep the v0.6.0 rank scheme ("1%=가장 큼"). Those metrics are single-direction-favorable and the `%` unit reads naturally.

## [0.7.1] - 2026-05-13

### Changed (friendly-name only — no behavior change)

- Number-input entities renamed from `측정 · <항목>` to `<항목> 입력` so the action is obvious on first read:
  - `측정 · 키` → `키 입력`
  - `측정 · 몸무게` → `몸무게 입력`
  - `측정 · 머리둘레` → `머리둘레 입력`
- Percentile-sensor parenthesized hints rephrased as school-ranking metaphors (more legible than the previous "작을수록 큼" which read as self-contradictory):
  - `백분위 · 키 (작을수록 큼)` → `백분위 · 키 (1%=가장 큼)`
  - `백분위 · 몸무게 (작을수록 무거움)` → `백분위 · 몸무게 (1%=가장 무거움)`
  - `백분위 · 머리둘레 (50 부근=정상)` → `백분위 · 머리둘레 (50%=정상)`
  - `백분위 · BMI (50 부근=정상)` → `백분위 · BMI (50%=정상)`
  - `백분위 · 신장별 몸무게 (50 부근=정상)` → `백분위 · 신장별 몸무게 (50%=정상)`
  - The hint values carry the `%` unit so they line up with the sensor's `unit_of_measurement` and avoid mixing "백분위" with "등" units.

`unique_id` for every entity is unchanged. No sensor value, attribute, or automation behavior changes; only the friendly names update.

## [0.7.0] - 2026-05-13

### Changed

- **Percentile sensors split into two display conventions** per the metric's clinical favorable direction:
  - `<child>_height_percentile`, `<child>_weight_percentile` — still **rank**: `100 - statistical_percentile`. A tall / heavy child shows a small number (~5), matching the school-rank intuition. ✅ unchanged from v0.6.0.
  - `<child>_head_percentile`, `<child>_bmi_percentile`, `<child>_weight_for_length_percentile` — sensor value now reports the **KDCA statistical percentile directly** (50 ≈ 정상, < 5 / > 95 = 양극단 진료 신호). These are bi-directionally concerning metrics; the single-direction rank scheme from v0.6.0 hid that.
- `statistical_percentile` attribute remains everywhere for templates that want the textbook value regardless of which display convention the sensor uses.
- `top_percent` attribute is preserved as `100 - statistical_percentile` everywhere (its historical meaning) — note that it now diverges from the sensor's native_value for head / BMI / weight-for-length.

### Friendly names now self-document the direction

Parenthesized hints added so dashboard users can read the sensor without re-checking docs:

- `백분위 · 키 (작을수록 큼)`
- `백분위 · 몸무게 (작을수록 무거움)`
- `백분위 · 머리둘레 (50 부근=정상)`
- `백분위 · BMI (50 부근=정상)`
- `백분위 · 신장별 몸무게 (50 부근=정상)`

### Summary phrasing

- Height / weight: unchanged from v0.6.0 — `"키: 또래 상위 5.3% (큰 편)"`.
- Head / BMI / weight-for-length: `"머리둘레: 또래 평균 수준 (정상 범위)"`, `"머리둘레: 또래 상위 3.0% (큰 편, 진료 참고)"`, `"BMI: 또래 하위 4.0% (작은 편, 진료 참고)"`. The `진료 참고` nudge appears once the statistical percentile leaves the 5–95 normal band.

### Automation example impact

- Example #4 (BMI 양극단) — thresholds (`below: 5`, `above: 95`) are unchanged but **regain their pre-v0.6.0 meaning**: `below: 5` flags **저체중**, `above: 95` flags **비만**. Comments updated.
- Example #2 (small-stature alert) stays at `above: 97` from v0.6.0 — height still uses the rank scheme.

### Why

User clarified that the original "smaller head = better" intuition was an adult-aesthetic call, not a clinical one. Head circumference is bi-directionally concerning (microcephaly < 5 percentile, macrocephaly > 95 percentile), and the same holds for BMI and weight-for-length. v0.7.0 keeps the school-rank UX for the two metrics where it's medically safe (height / weight) and restores the clinical convention everywhere else.

## [0.6.0] - 2026-05-13

### Changed (BREAKING — sensor numeric value meaning is inverted)

- **All percentile sensors now report a rank percent (`100 - statistical_percentile`) instead of the KDCA statistical percentile.** A tall child now shows a *small* number ("키 위치 = 5") and a small child shows a *large* number ("키 위치 = 90"), matching the school-ranking intuition the user expects.
- Affected sensors: `<child>_height_percentile`, `_weight_percentile`, `_head_percentile`, `_bmi_percentile`, `_weight_for_length_percentile`.
- `summary_ko` is rewritten to reuse the same rank number ("키: 또래 상위 5.3% (큰 편)" / "키: 또래 상위 95.0% (작은 편)" / "키: 또래 평균 수준"), so the on-card text and the sensor value never disagree.
- The original KDCA statistical percentile is preserved as a new attribute `statistical_percentile` for users who want the textbook form in their own templates.
- `top_percent` attribute is kept (same numeric value as the new `native_value`); existing templates that read `top_percent` continue to work unchanged.

### Automation example impact

- `docs/examples/automation-examples.yaml` updated:
  - Example #2 (small-stature alert): `below: 3` → `above: 97` to preserve the original "kid is short" intent under the inverted scale.
  - Example #4 (BMI extremes): threshold values unchanged (5 / 95) but the *meaning* flipped — `below: 5` now flags an unusually **high** BMI (비만 경향), `above: 95` flags an unusually **low** BMI (저체중 경향). The dual-threshold alert keeps catching both ends as before.
- Any automation users wrote against v0.4.0 / v0.5.0 percentile sensors needs the same flip. There are no on-disk migrations because `unique_id` is unchanged.

### Notes

- KDCA reference tables are not changed; the inversion is purely a display-layer decision so dashboard numbers behave like rankings (smaller = better-ranked for height, etc.).
- No bundled-data changes; care_tuition `data_year` still 2026; stale-check cron untouched.

## [0.5.0] - 2026-05-12

### Changed

- **Entity friendly names regrouped by category** so HA's sort-by-name view keeps related entities together. New form is `<카테고리> · <항목>`:
  - 측정 · 키 / 몸무게 / 머리둘레 (number inputs)
  - 백분위 · 키 / 몸무게 / 머리둘레 / BMI / 신장별 몸무게
  - 일정 · 다음 예방접종 / 다음 검진 / 이번 달 예방접종 / 이번 달 검진
  - 보육료 · 표준 / 정부지원금 / 본인부담금
  - 캘린더 · 예방접종 / 검진
  - 정보 · BMI 수치 / 월령 (개월 수)  ← `월령` was unfamiliar to non-medical users; the parenthesized hint stays.
- **`summary_ko` now mirrors the sensor's raw percentile**, so the on-card number always matches the sensor's native value. Previous form `"키: 또래 평균 상위 5.3%"` (when the percentile was 94.7) made two numbers visible at once and was easy to misread. New form: `"키: 또래보다 큰 편 (백분위 94.7)"` / `"몸무게: 또래보다 적게 나가는 편 (백분위 12.5)"` / `"BMI: 또래 평균 수준 (백분위 50.0)"`. Direction adjectives are picked per metric (키/머리둘레/BMI = "큰/작은", 몸무게/신장별 체중 = "많이/적게 나가는").
- `top_percent` attribute is preserved unchanged for users who prefer the inverted view in their own templates / cards.

### Notes

- `unique_id` for every entity is unchanged, so existing v0.4.0 installs keep their `entity_id` after upgrade — only the friendly name shifts. Brand-new installs (HACS first-install) pick up category-prefixed `entity_id` slugs.
- No bundled-data changes; `data_year` still 2026, `care_tuition_stale_check.yml` cron untouched.
- Donation QR table added to README (Toss + PayPal) — same pattern already in `ha-app-dhlottery` and `kr_component_kit`.

## [0.4.0] - 2026-05-12

### Added
- **Childcare tuition (보육료) integration** — new `data/care_tuition_kr.json` table covering 만 0~6세반 age classes, plus a `care_tuition.py` lookup module.
- Three new sensors per child: `<child>_표준보육료`, `<child>_보육료_정부지원금`, `<child>_보육료_본인부담금` (unit: KRW). Each surfaces the matching age-class tier and exposes raw + placeholder flag in `extra_state_attributes`.
- LLM tool `get_care_tuition` — answers "이번 달 보육료 얼마야?" / "정부지원금 얼마?" with the tier matching the child's current age class.
- Release-gate script `scripts/check_care_tuition.py`: validates 만 0~6세반 coverage, age-range monotonicity, plausible `data_year`, no all-zero tiers when real values are present, and `parent_share + government_subsidy == standard_tuition`. Wired into the CI matrix in non-strict mode; run with `--strict` before tagging a release.

### Data
- Tuition table populated with the **2026년도 보육사업안내 (교육부)** figures:
  - 0세반 584,000원 · 1세반 515,000원 · 2세반 426,000원 · 3~5세반 280,000원 (누리공통과정).
  - 만 6세반: 취학유예 시(2019년생, 1차 한정) 만 5세반 단가(280,000)를 동일 적용.
  - 전 연령 종일반 기준 본인부담금 0원 (무상보육).
- Citation in `_meta`: 발간등록번호 `11-1342000-100026-10`, 교육부, effective `2026-01-01`.
- Source URL pinned to a public mirror of the official 부록 PDF — replace with the current 교육부 누리집 link when refreshing for 2027.

### Notes
- Boychild care policy moved from 보건복지부 → 교육부 in 2026 (유보통합). When updating for future years, use 교육부 누리집 as the primary source.
- Schema for `care_tuition_kr.json` is intentionally simple so users can paste annual updates with minimal effort.
- Coordinator now exposes `data["care_tuition"]` (dict or `None`) with the matched tier.

## [0.3.0] - 2026-05-12

### Added
- BMI percentile sensor (`sensor.<child>_bmi_percentile`) — derived from latest height + weight, gated to ≥24 months per KDCA reference range.
- Next-event timestamp sensors (`sensor.<child>_next_vaccine`, `sensor.<child>_next_checkup`) using `device_class: timestamp` so dashboards render relative-time tiles and automations can trigger on `numeric_state` directly.
- Additional automation examples: BMI extreme-percentile alert and TIMESTAMP-driven D-day notifications.

### Notes
- Existing growth percentile sensor unique_ids unchanged; BMI uses a new `<child_id>_bmi_percentile` unique_id.
- LLM `get_growth_percentiles` tool now includes BMI when applicable (no schema change).

## [0.2.0] - 2026-05-12

### Added
- KDCA 2017 full LMS tables bundled (height/weight/BMI/head, 0-228 months, both sexes).
- Weight-for-length percentile (recumbent length <2y, standing height 2y+) — three age bands per sex.
- `number` platform: `<child>_height` / `_weight` / `_head` entities for one-tap dashboard input.
- Same-date measurements automatically merge into a single record.
- LLM tools: `get_next_vaccine`, `get_next_checkup`, `get_growth_percentiles`, `list_upcoming_events`.
- `record_measurement` service for backfilling historical values.
- Korean + English translations.
- Documentation: installation-ko/en, automation examples, data-sources attribution.
- CI: hassfest + HACS validation + pytest matrix + security-grep for personal identifiers.
- Integration tests via `pytest-homeassistant-custom-component` (Linux only).

### Reference
- 질병관리청 2017 소아청소년 성장도표 — 공공누리 제1유형
- 질병관리청 표준 예방접종 일정 (NIP) — 공공누리 제1유형
- 보건복지부 영유아 건강검진 표준 7회 일정 — 공공누리 제1유형

## [0.1.0] - 2026-05-12

### Added
- Initial scaffold (M0): repository structure, manifest, config flow.
