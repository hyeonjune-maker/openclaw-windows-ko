# Korean localization for OpenClaw Windows

Unofficial Korean WinUI resources and a small Python tool for updating them when [OpenClaw Windows](https://github.com/openclaw/openclaw-windows-node) changes. This repository contains translation sources. It does not install an app or change your settings.

## Build a resource file

Use Python 3.10+ with the standard library. From this directory, run the following with the path to your trusted checkout's English resources.

```sh
python sync.py ../openclaw-windows-node/src/OpenClaw.Tray.WinUI/Strings/en-us/Resources.resw Resources.resw
```

The output path must be new. The script reports keys needing review, uses English for new or changed strings and drops obsolete keys. It checks common format placeholders in reused translations. To reproduce the baseline locally, run `python sync.py English.resw sample.resw`.

For source integration, place the generated file in `src/OpenClaw.Tray.WinUI/Strings/ko-kr/` in a development checkout. Follow the upstream [localization guide](https://github.com/openclaw/openclaw-windows-node/blob/main/docs/LOCALIZATION.md) and check the locale list in App.xaml.cs before testing a language override. No Windows binary is distributed.

## Compatibility

The [baseline](https://github.com/openclaw/openclaw-windows-node/commit/5e4d198652691f6599a2e4042ece1059898b7c25) has 4,519 matching resource keys, including 72 values identical to English. Against [dbd5bcf](https://github.com/openclaw/openclaw-windows-node/commit/dbd5bcf50ee853bef43d9fa6da582a399ca1e21f), 4,497 values can be reused. The other 240 strings stay in English pending review. Runtime layout and packaging have not been verified.

For corrections, include a resource key, suggested Korean wording and UI context. Omit private messages and account details.

Original English resources copyright 2025 OpenClaw Foundation. See LICENSE for the MIT terms. This project is independent of the upstream team.
