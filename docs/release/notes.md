**English** · [简体中文](notes.zh_CN.md)

# AI Passport Agent v0.8.2

Streamlined Muse pairing without duplicate Wi-Fi setup and web assistant renaming · 2026-12-02

## Highlights

- **Skip duplicate Wi-Fi setup during Muse pairing.** When Passport already has a saved Wi-Fi network, **Settings → Agent → Pair Muse** advertises as `MuseGadget-Pass-XXXXXX` and lets the Muse app skip network selection and password entry, with NVS erase-retry protection when saving credentials.
- **Rename saved assistants in the web studio.** Expand **Connection settings** on any saved assistant (Muse, OpenClaw or Hermes) to edit its display name and save it alongside proxy settings.

## Install or update

Open <https://ai-passport-agent.codelife.me/> in desktop Chrome or Edge, connect
Passport over USB and choose **Update firmware** with **Keep settings** enabled.
This application-only update preserves saved networks, assistants and device
identity.

Existing gateway adapters and Muse credentials remain compatible; no re-pairing
is required for this update.

## Validation and limits

The firmware build, merged-image layout, host tests, web unit tests and browser
end-to-end checks pass. The device has no PSRAM and the application partition
remains nearly full, so future additions need a size check.
