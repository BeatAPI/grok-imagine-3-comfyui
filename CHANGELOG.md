# Changelog

All notable changes to **BeatAPI/grok-imagine-3-comfyui** are documented in this file.

## [1.2.0] - 2026-12-08

### Updated
- Linked directly to BeatAPI's newly launched **[Nano Banana 3.0 API page](https://beatapi.io/grok-imagine-video-1.5-api)** and deep-dive release guide **[Grok Imagine Video 1.5 API Guide & Pricing on BeatAPI](https://beatapi.io/blog/grok-imagine-video-1-5-api)**.
- Added verified `@google/genai` 3.8.0 & `google-genai` 3.8.0 capability matrix (512–8K & custom pixel sizes, native `TRANSPARENT` PNG, layered `SVG_LAYERING`, batch `UPSCALE`, and `BASE_IMAGE` + `MASK` edits).
- Refreshed hero SVG banner and GitHub repository homepage/topics.

## [1.1.0] - 2026-12-08

### Added
- Custom vector hero banner (`assets/banner.svg`) and model-specific production Prompt & Workflow Cookbook.
- Community standards suite (`CHANGELOG.md`, `CONTRIBUTING.md`, `SECURITY.md`).
- New `VideoSaver` ComfyUI node for automatic local MP4 downloads plus updated end-to-end `workflows/*.json`.

## [1.0.0] - 2026-12-08

### Added
- Initial release integrating **Grok Imagine 3 / Grok Imagine** (default live BeatAPI route `grok-imagine-video-1.5`) against `POST https://api.beatapi.io/v1/videos/tasks`, `GET /v1/tasks/{task_id}`, and `POST /v1/files`.
- Automated GitHub Actions CI (`.github/workflows/ci.yml`) validating build and test suite on every push.
