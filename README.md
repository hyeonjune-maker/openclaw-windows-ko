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

The [current baseline](https://github.com/openclaw/openclaw-windows-node/commit/dbd5bcf50ee853bef43d9fa6da582a399ca1e21f) contains 4,737 keys. This independent edition covers all 240 new or revised strings since the preceding baseline. 54 values match English, including names and format strings. Key parity and placeholders were checked locally. Layout and packaging have not been verified.

최신 기준 파일로 교체한 뒤 아래 명령을 실행하면 새로 검토할 키와 영어로 남긴 항목 수가 표시됩니다. 오류 제보에는 리소스 키와 수정 제안만 넣어 주세요.

    python sync.py English.resw sample.resw

For corrections, include a resource key, suggested Korean wording and UI context. Omit private messages and account details.

Original English resources copyright 2025 OpenClaw Foundation. See LICENSE for the MIT terms. This project is independent of the upstream team.
