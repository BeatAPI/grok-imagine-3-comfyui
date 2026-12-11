<p align="center">
  <img src="assets/banner.svg" alt="Grok Imagine 3 / Grok Imagine ComfyUI Custom Nodes by BeatAPI" width="100%" />
</p>

# Grok Imagine 3 / Grok Imagine ComfyUI Custom Nodes — Zero-VRAM Cloud Inference (by BeatAPI)

[![CI](https://github.com/BeatAPI/grok-imagine-3-comfyui/actions/workflows/ci.yml/badge.svg)](https://github.com/BeatAPI/grok-imagine-3-comfyui/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/BeatAPI/grok-imagine-3-comfyui?style=flat-square&color=1258ff)](https://github.com/BeatAPI/grok-imagine-3-comfyui/releases)
[![Powered by BeatAPI](https://img.shields.io/badge/Powered%20by-BeatAPI-1258ff?style=flat-square)](https://beatapi.io/grok-imagine-video-1.5-api)
[![ComfyUI Custom Nodes](https://img.shields.io/badge/ComfyUI-Custom%20Nodes-10b981?style=flat-square)](https://github.com/BeatAPI/grok-imagine-3-comfyui)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg?style=flat-square)](LICENSE)

> **Watchlist Notice:** xAI has not published a public Grok Imagine 3 API yet. This repository does not fabricate Grok Imagine 3 specs or pricing: it ships production-tested integrations targeting BeatAPI’s live **Grok Imagine Video 1.5** (`grok-imagine-video-1.5`, 1–15s up to 1080p at **64–69% off fal list**, plus up to 7 reference images) alongside companion **Grok Imagine Image 2.0** (`grok-imagine-image-2.0`, **$0.026/img**, 35% off fal), with `BEATAPI_MODEL` ready for Day-0 switching when Grok Imagine 3 launches.

Run **BeatAPI's Grok Imagine 3 / Grok Imagine pipeline** (`grok-imagine-video-1.5`) inside ComfyUI with **zero local GPU VRAM** and **zero third-party HTTP dependencies** (built on Python's stdlib `urllib.request`). Local ComfyUI `IMAGE` tensors are encoded to PNG and uploaded automatically via BeatAPI `POST /v1/files`.

- **Model Page & Docs:** [beatapi.io/grok-imagine-video-1.5-api](https://beatapi.io/grok-imagine-video-1.5-api)
- **Official Launch & SDK 3.8.0 Guide:** [Grok Imagine Video 1.5 API Guide & Pricing on BeatAPI](https://beatapi.io/blog/grok-imagine-video-1-5-api)
- **All BeatAPI Models:** [beatapi.io/models](https://beatapi.io/models)
- **Get a BeatAPI API Key:** [beatapi.io/dashboard/apikeys](https://beatapi.io/dashboard/apikeys)

## Architecture

```mermaid
flowchart LR
  A["ComfyUI Canvas (Local IMAGE Tensors)"] --> B["BeatAPI Grok Imagine 3 Custom Nodes"]
  B -->|"Optional local media"| C["POST /v1/files"]
  C -->|"Public HTTPS URL"| B
  B -->|"Idempotency-Key + model=grok-imagine-video-1.5"| D["POST /v1/videos/tasks"]
  D -->|"task_id"| E["Poll GET /v1/tasks/{id} or Webhook"]
  E -->|"succeeded"| F["MP4 Video URL + Usage Receipt"]
  E -->|"failed / moderated"| G["100% Automatic Refund"]
```

## Included Node & Parameters (`BeatAPIGrokImagine3VideoNode`)

Category: **`BeatAPI/Grok Imagine 3`**

- **`BeatAPIGrokImagine3VideoNode`** — Generates video on BeatAPI (`POST /v1/videos/tasks`), uploads ComfyUI `IMAGE` tensors via `POST /v1/files`, and returns `video_url` + `task_id`.
- **`BeatAPIGrokImagine3VideoSaver`** — Downloads `video_url` directly into ComfyUI's `output/` folder as a local `.mp4` file (zero external packages) and returns `(file_path, bytes_written)`.

| Input / Output | Direction | Type | Description |
| --- | --- | --- | --- |
| `prompt` | Required | `STRING` | Generation script (up to 4,096 chars). |
| `model` | Required | `ENUM` | Selectable live models: `grok-imagine-video-1.5`. |
| `duration` | Required | `INT` | Clip length in whole seconds (1–15s). |
| `resolution` | Required | `ENUM` | Output tier: `480p`, `720p`, `1080p`. |
| `aspect_ratio` | Required | `ENUM` | Aspect ratio (`1:1`, `16:9`, `9:16`, `3:2`, `2:3`, `auto`). |
| `first_frame` / `last_frame` | Optional | `IMAGE` | Local ComfyUI tensors auto-uploaded to BeatAPI `POST /v1/files`. |
| `reference_video_url` / `reference_audio_url` | Optional | `STRING` | Public HTTPS reference media URLs for omni-modal guidance. |
| `custom_model_override` | Optional | `STRING` | Override model slug at runtime (or set `BEATAPI_MODEL` env var) for Day-0 switching. |
| `video_url` / `task_id` | Output | `STRING` | Final watermark-free MP4 URL and BeatAPI task receipt ID. |

## Installation

### Option 1: Git Clone (Recommended)

```bash
cd ComfyUI/custom_nodes
git clone https://github.com/BeatAPI/grok-imagine-3-comfyui.git
cd grok-imagine-3-comfyui
pip install -r requirements.txt
```

Restart ComfyUI and search for **`BeatAPI Grok Imagine 3`** in the node menu.

### Option 2: API Key Configuration

Create a BeatAPI Bearer key at [beatapi.io/dashboard/apikeys](https://beatapi.io/dashboard/apikeys), then either:
1. Export `BEATAPI_API_KEY="sk-your-beatapi-key"` before launching ComfyUI (recommended so keys are never stored inside saved workflow JSONs), **or**
2. Paste the key directly into the node's optional `api_key` widget for quick testing.

## Ready-to-Import ComfyUI Workflows

Drag and drop any JSON file from [`workflows/`](workflows/) directly onto your ComfyUI canvas:

- [`workflows/text-to-video.json`](workflows/text-to-video.json) — Prompt-only video generation outputting `video_url` and `task_id`.
- [`workflows/image-to-video.json`](workflows/image-to-video.json) — `LoadImage` wired into `first_frame` (uploads automatically to `POST /v1/files`).
- [`workflows/reference-to-video.json`](workflows/reference-to-video.json) — Subject/character consistency template ready for multi-modal reference URLs.

## Production Prompt & Workflow Cookbook (Grok Imagine Video 1.5 / Grok Imagine 3 Watchlist)

Live `grok-imagine-video-1.5` on BeatAPI delivers **64–69% lower pricing than fal** (**$0.20 / $0.40 / $0.72 per 8s clip** at 480p/720p/1080p) alongside companion **Grok Imagine Image 2.0** (`$0.026/img`):

### Recipe 1: High-Volume 8s Social Video Generation at 720p (`$0.40/clip`)
- Default `duration: 8`, `resolution: "720p"`, `aspect_ratio: "9:16"` (64% below fal’s `$1.12`):
  > *"Dynamic low-angle tracking shot following a matte-silver electric coupe accelerating through a rain-slicked neon tunnel at dusk, crisp water spray and lens reflections."*

### Recipe 2: Multi-Reference Continuity (`reference_images`, 1–7 URLs)
- At `480p` or `720p`, supply up to 7 `reference_images` to anchor subjects and locations; at `1080p` (`$0.72/8s`), supply at most 1 image and **omit `aspect_ratio`** when passing a first-frame `images` array.

### Recipe 3: Image-First Storyboarding with `grok-imagine-image-2.0`
- Generate keyframe stills first on `POST /v1/images/tasks` with `model: "grok-imagine-image-2.0"` (**$0.026/img**, 35% off fal), then animate the approved frame on `grok-imagine-video-1.5`.

## Why Use BeatAPI for Grok Imagine 3?

| Capability | BeatAPI (`grok-imagine-video-1.5`) | Typical Third-Party Wrappers |
| --- | --- | --- |
| **Verified Pay-As-You-Go Rates** | 480p (grok-imagine-video-1.5): **$0.025**/s · 720p (grok-imagine-video-1.5): **$0.05**/s · 1080p (grok-imagine-video-1.5): **$0.09**/s | Often marked up or bundled into expiring credits |
| **Pricing Benchmark** | fal list for 8s clips: $0.64 (480p) · $1.12 (720p) · $2.00 (1080p) — BeatAPI saves 64–69% on video and 35% on Image 2.0 | Opaque credit multipliers |
| **Failed / Moderated Jobs** | **100% automatic refund** to balance | Frequently non-refundable |
| **Idempotency & Retries** | Native `Idempotency-Key` header prevents duplicate charges | Rare or manual |
| **Unified Multi-Model Gateway** | One Bearer key unlocks video, image, audio, and LLM routes on `api.beatapi.io` | Separate keys & schemas per vendor |
| **Zero-Code Day-0 Upgrade** | Override `BEATAPI_MODEL` when next-gen model ID ships | Hardcoded routes require rewrites |

## Verified Live BeatAPI Pricing

| Tier | BeatAPI Rate | Notes |
| --- | --- | --- |
| `480p (grok-imagine-video-1.5)` | **$0.025** / second | $0.20 per 8s clip (69% off fal $0.64) |
| `720p (grok-imagine-video-1.5)` | **$0.05** / second | $0.40 per 8s clip (64% off fal $1.12) |
| `1080p (grok-imagine-video-1.5)` | **$0.09** / second | $0.72 per 8s clip (64% off fal $2.00; max 1 image) |

## Live Gateway Contract & Practical Notes

- **Gateway Base URL:** `https://api.beatapi.io`
- **Create Task Endpoint:** `POST /v1/videos/tasks`
- **Task Status Endpoint:** `GET /v1/tasks/{task_id}`
- **Media Upload Endpoint:** `POST /v1/files` (raw binary body + exact `Content-Type` + explicit `Content-Length`)
- **Default Live Model:** `grok-imagine-video-1.5` (selectable live models: `grok-imagine-video-1.5`)
- Strict OpenAPI schema (`additionalProperties: false`): supports `duration` (1–15s, default 8), `resolution` (`480p`/`720p`/`1080p`), `aspect_ratio`, `images` (1 first-frame), and `reference_images` (1–7 URLs).
- Do NOT combine `images` with `reference_images`, and omit `aspect_ratio` whenever a first-frame `images` URL is passed.
- At `1080p`, supply at most 1 image; `480p` and `720p` accept up to 7 `reference_images`.
- For still images with the same BeatAPI key, call `grok-imagine-image-2.0` on `POST /v1/images/tasks` at $0.026/img (35% off fal, up to 5 reference images).

## Troubleshooting & HTTP Status Codes

| HTTP Status | Meaning | How to Fix |
| --- | --- | --- |
| `401 Unauthorized` | Missing or invalid `BEATAPI_API_KEY` | Generate or rotate your Bearer key at [beatapi.io/dashboard/apikeys](https://beatapi.io/dashboard/apikeys). |
| `402 Payment Required` | Insufficient USD balance for selected tier | Top up your BeatAPI balance; failed jobs are refunded automatically. |
| `413 / 415` | Upload file exceeds size limit or unsupported MIME | Keep images/audio ≤ 50 MB and videos ≤ 100 MB; send raw bytes with exact `Content-Type` & `Content-Length`. |
| `422 Unprocessable Entity` | Parameter outside live model contract | Do not send `aspect_ratio` alongside `images` on `grok-imagine-video-1.5`; verify duration/resolution bounds. |
| `429 Too Many Requests` | Short-term burst rate limit hit | Respect `Retry-After` and reuse the same `Idempotency-Key` when retrying safely. |
| `status: "failed"` | Upstream render or safety check failed | Inspect `task.error.message`; BeatAPI automatically refunds failed tasks. |

## Frequently Asked Questions (FAQ)

### 1. Is Grok Imagine 3 / Grok Imagine officially released yet?
No. xAI (Grok Imagine) has not launched a confirmed public `grok-imagine-3` API endpoint yet. Rather than shipping fake placeholders, this ComfyUI custom node pack runs today against BeatAPI’s live **`grok-imagine-video-1.5`** production route and lets you switch on Day 0 via `BEATAPI_MODEL`.

### 2. How much does it cost to run Grok Imagine 3 via BeatAPI?
Live Grok Imagine Video 1.5 on BeatAPI: 480p $0.025/s ($0.20/8s, 69% off fal) · 720p $0.05/s ($0.40/8s, 64% off) · 1080p $0.09/s ($0.72/8s, 64% off); Image 2.0 $0.026/img. There is no monthly seat subscription—you only pay for succeeded output seconds.

### 3. How do I switch models when a new Grok Imagine 3 model ID launches?
Set `BEATAPI_MODEL=<new-model-id>` (or pass the `model` parameter directly in your ComfyUI custom node pack). Because BeatAPI normalizes `POST /v1/videos/tasks` and `GET /v1/tasks/{task_id}`, your integration keeps working without rewriting request or polling logic.

### 4. Does this support reference inputs and watermark-free output?
Yes. Live `grok-imagine-video-1.5` accepts up to **7 reference images** (`reference_images (1–7 URLs)`) with resolutions up to **1080p** and clean watermark-free MP4 output.

### 5. Do I get charged if a generation fails or hits content moderation?
No. BeatAPI automatically refunds 100% of the task charge when a job ends in `failed` or `canceled` status, and every `POST` request includes an `Idempotency-Key` to prevent duplicate billing on network retries.

### 6. Do I need a local GPU with high VRAM to run these ComfyUI nodes?
No. All inference runs remotely on BeatAPI’s infrastructure. Your ComfyUI machine only converts input `IMAGE` tensors to PNG and uploads them to `POST /v1/files` using Python’s built-in `urllib.request` (zero extra HTTP dependencies).

## Running Tests

```bash
python3 -m unittest discover -s tests -v
```

Verifies node registration (`NODE_CLASS_MAPPINGS`), input schema integrity, URL extraction, and all workflow JSON files without making live network calls.

## Related BeatAPI Projects

- **Live BeatAPI Model Page & Playground:** [beatapi.io/grok-imagine-video-1.5-api](https://beatapi.io/grok-imagine-video-1.5-api)
- **Grok Imagine Image 2.0 API ($0.026/img):** [beatapi.io/grok-imagine-image-2.0-api](https://beatapi.io/grok-imagine-image-2.0-api)
- **Grok Imagine Video 1.5 vs Veo 3.1:** [beatapi.io/blog/grok-imagine-video-1-5-vs-veo-3-1](https://beatapi.io/blog/grok-imagine-video-1-5-vs-veo-3-1)
- **Grok API Pricing Overview:** [beatapi.io/blog/grok-api-pricing](https://beatapi.io/blog/grok-api-pricing)
- **All BeatAPI Models:** [beatapi.io/models](https://beatapi.io/models)
- **MCP Server (Claude / Cursor / Glama):** [BeatAPI/grok-imagine-3-mcp](https://github.com/BeatAPI/grok-imagine-3-mcp)
- **n8n Community Node:** [BeatAPI/n8n-nodes-grok-imagine-3](https://github.com/BeatAPI/n8n-nodes-grok-imagine-3)
- **Python / Node.js / cURL Starter Kit:** [BeatAPI/grok-imagine-3-api](https://github.com/BeatAPI/grok-imagine-3-api)
- **BeatAPI CLI & Agent Skill:** [BeatAPI/beatapi-cli](https://github.com/BeatAPI/beatapi-cli) · [BeatAPI/beatapi-skill](https://github.com/BeatAPI/beatapi-skill)

## License

MIT — see [LICENSE](LICENSE).
