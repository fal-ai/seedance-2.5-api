# Seedance 2.5 API (US-Hosted)

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![JavaScript](https://img.shields.io/badge/JavaScript-ES2020+-yellow.svg)](https://nodejs.org)
[![fal.ai](https://img.shields.io/badge/Platform-fal.ai-purple.svg)](https://fal.ai)

The official API for **[Seedance 2.5](https://fal.ai/seedance-2.5)** - ByteDance's most advanced video generation model. Up to 30-second clips, up to 4K output, native audio, omni-modal references, and video editing and extension in one model.

Available now on [fal.ai](https://fal.ai) with US hosting and US contracting, open to companies worldwide.

> **[Get Started with Seedance 2.5](https://fal.ai/seedance-2.5)** - See examples, specs and pricing for Seedance 2.5 on fal.ai, or [open the playground](https://fal.ai/models/bytedance/seedance-2.5/us/text-to-video).

## What is Seedance 2.5?

[Seedance 2.5](https://fal.ai/seedance-2.5) is ByteDance's state-of-the-art video generation model, available as a text to video API, image to video API and reference to video API through [fal.ai](https://fal.ai). It generates 4 to 30-second clips from 480p up to 4K, with synchronized sound effects, ambient audio and lip-synced speech. Reference to video accepts up to 30 images, 10 videos and 10 audio files in one request, and can also edit or extend an existing video. Draft mode lets you preview a shot cheaply at 480p, then complete the same shot at 1080p or 4K.

## Why Seedance 2.5 on US-Hosted Infrastructure?

Before a video model can enter a production workflow, companies need infrastructure, contracting, security and governance that pass internal review. fal's US-hosted Seedance 2.5 endpoints are built for exactly that. [Read more on fal.ai](https://fal.ai/seedance-2.5-us-hosting).

- **US-hosted infrastructure** - Seedance 2.5 runs on fal's US-hosted infrastructure, available to companies worldwide that need their production material to stay on US infrastructure.
- **A US contractual counterparty** - Agreements you sign with fal, a US company, so there is no separate contract with a foreign-domiciled model provider to work through procurement.
- **Enterprise controls for real production** - The security and governance controls needed to bring generative media into real production environments and pass internal review.
- **Built for studios handling sensitive material** - Work with scripts, unreleased footage, intellectual property and talent likenesses on infrastructure and terms your legal and security teams can approve.
- **Public endpoints, no request access** - Open any endpoint in the playground or call it from the API with your fal key today.

---

## Features

- **Text to Video** - Generate cinematic video from text prompts
- **Image to Video** - Animate a still image, or transition between a start and an end frame
- **Reference to Video (Omni-Modal)** - Condition on up to 30 images, 10 videos and 10 audio files
- **Video Editing and Extension** - Edit a reference video or continue it with `task: "editing"` or `task: "extension"`
- **Draft Mode** - Preview at 480p, then complete the chosen draft at 1080p or 4K
- **Up to 30 seconds** - Generate 4-30 second clips, or let the model pick the length with `"auto"`
- **Up to 4K** - 480p, 720p, 1080p and 4K output
- **Native Audio** - Synchronized sound effects, ambient audio, and lip-synced speech at no extra cost
- **Multiple Aspect Ratios** - 16:9, 9:16, 4:3, 3:4, 1:1, 21:9 ultrawide
- **Production Output Options** - MP4 or MOV, H.264 or H.265, high bitrate mode, optional last frame

## Quick Start

### Seedance 2.5 Python

```bash
pip install fal-client
```

```python
import fal_client

result = fal_client.subscribe(
    "bytedance/seedance-2.5/us/text-to-video",
    arguments={
        "prompt": "A cinematic slow-motion shot of a golden eagle soaring through a mountain valley at sunrise.",
        "resolution": "1080p",
        "duration": "10",
        "aspect_ratio": "16:9",
        "generate_audio": True,
    },
)

print(result["video"]["url"])
```

### Seedance 2.5 JavaScript

```bash
npm install @fal-ai/client
```

```javascript
import { fal } from "@fal-ai/client";

const result = await fal.subscribe("bytedance/seedance-2.5/us/text-to-video", {
  input: {
    prompt:
      "A cinematic slow-motion shot of a golden eagle soaring through a mountain valley at sunrise.",
    resolution: "1080p",
    duration: "10",
    aspect_ratio: "16:9",
    generate_audio: true,
  },
});

console.log(result.data.video.url);
```

### cURL

```bash
curl -X POST https://fal.run/bytedance/seedance-2.5/us/text-to-video \
  -H "Authorization: Key $FAL_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "prompt": "A cinematic slow-motion shot of a golden eagle soaring through a mountain valley at sunrise.",
    "resolution": "1080p",
    "duration": "10",
    "aspect_ratio": "16:9",
    "generate_audio": true
  }'
```

---

## Endpoints

Seedance 2.5 is available across three generation modes, plus a draft completion endpoint. All endpoints run on US-hosted infrastructure and are open to customers worldwide.

| Endpoint | Model ID | Pricing |
|---|---|---|
| [Text to Video](https://fal.ai/models/bytedance/seedance-2.5/us/text-to-video) | `bytedance/seedance-2.5/us/text-to-video` | $0.0214 / 1K tokens |
| [Image to Video](https://fal.ai/models/bytedance/seedance-2.5/us/image-to-video) | `bytedance/seedance-2.5/us/image-to-video` | $0.0214 / 1K tokens |
| [Reference to Video](https://fal.ai/models/bytedance/seedance-2.5/us/reference-to-video) | `bytedance/seedance-2.5/us/reference-to-video` | $0.0214 / 1K tokens |
| [Draft Complete](https://fal.ai/models/bytedance/seedance-2.5/us/draft/complete) | `bytedance/seedance-2.5/us/draft/complete` | $0.0214 / 1K tokens |

> Token count scales with resolution and duration. Each model page shows the cost for your settings. Generating audio does not change the price.

---

## API Reference

### Text to Video

Generate video from a text prompt.

**Model ID:** `bytedance/seedance-2.5/us/text-to-video`

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `prompt` | string | Yes | - | Text description of the video to generate |
| `resolution` | string | No | `"720p"` | `"480p"`, `"720p"`, `"1080p"`, `"4k"` |
| `duration` | string | No | `"auto"` | `"auto"` or `"4"` through `"30"` seconds |
| `aspect_ratio` | string | No | `"auto"` | `"auto"`, `"21:9"`, `"16:9"`, `"4:3"`, `"1:1"`, `"3:4"`, `"9:16"` |
| `generate_audio` | boolean | No | `true` | Generate synchronized audio |
| `draft` | boolean | No | `false` | Generate a 480p draft and return a `draft_id` (see [Draft Mode](#draft-mode)) |
| `output_format` | string | No | `"mp4"` | `"mp4"` or `"mov"` |
| `codec` | string | No | `"auto"` | `"auto"`, `"H264"`, `"H265"` |
| `bitrate_mode` | string | No | `"standard"` | `"standard"` or `"high"` |
| `return_last_frame` | boolean | No | `false` | Also return the last frame as an image |
| `end_user_id` | string | No | - | Unique identifier for end-user tracking |

```python
result = fal_client.subscribe(
    "bytedance/seedance-2.5/us/text-to-video",
    arguments={
        "prompt": "A timelapse of a flower blooming in a sunlit garden, soft bokeh background.",
        "resolution": "1080p",
        "duration": "10",
        "aspect_ratio": "16:9",
        "generate_audio": True,
    },
)
```

---

### Image to Video

Animate a static image with motion, physics, and optional audio. The output keeps the aspect ratio of the input image.

**Model ID:** `bytedance/seedance-2.5/us/image-to-video`

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `image_url` | string | Yes | - | URL of the starting frame image (JPEG, PNG, WebP, BMP, TIFF, GIF, HEIC, HEIF, max 30 MB) |
| `prompt` | string | No | - | Text description of the desired motion |
| `end_image_url` | string | No | - | URL of the ending frame for start-to-end transitions |
| `resolution` | string | No | `"720p"` | `"480p"`, `"720p"`, `"1080p"`, `"4k"` |
| `duration` | string | No | `"auto"` | `"auto"` or `"4"` through `"30"` seconds |
| `generate_audio` | boolean | No | `true` | Generate synchronized audio |
| `draft` | boolean | No | `false` | Generate a 480p draft and return a `draft_id` |
| `output_format` | string | No | `"mp4"` | `"mp4"` or `"mov"` |
| `codec` | string | No | `"auto"` | `"auto"`, `"H264"`, `"H265"` |
| `bitrate_mode` | string | No | `"standard"` | `"standard"` or `"high"` |
| `return_last_frame` | boolean | No | `false` | Also return the last frame as an image |
| `end_user_id` | string | No | - | Unique identifier for end-user tracking |

```python
result = fal_client.subscribe(
    "bytedance/seedance-2.5/us/image-to-video",
    arguments={
        "prompt": "She slowly turns to face the camera, wind catching her hair.",
        "image_url": "https://example.com/portrait.jpg",
        "resolution": "1080p",
        "duration": "8",
        "generate_audio": True,
    },
)
```

#### Start-to-End Frame Transition

```python
result = fal_client.subscribe(
    "bytedance/seedance-2.5/us/image-to-video",
    arguments={
        "prompt": "Smooth transition from day to night, the sky gradually darkens as city lights turn on.",
        "image_url": "https://example.com/day.jpg",
        "end_image_url": "https://example.com/night.jpg",
        "resolution": "1080p",
        "duration": "10",
    },
)
```

---

### Reference to Video (Omni-Modal)

The most powerful Seedance 2.5 endpoint. Generate video conditioned on any combination of reference images, videos, and audio - character consistency, style transfer, lip-sync, motion transfer and multi-scene composition - or edit and extend an existing video, all in one model.

Use `@Image1`, `@Video1`, `@Audio1` syntax in your prompt to reference inputs. Use scene cuts and timestamps to control pacing (e.g. "Cut scene to...", "At 5 seconds...").

**Model ID:** `bytedance/seedance-2.5/us/reference-to-video`

**Capabilities:** character consistency, style transfer, lip-sync, motion transfer, multi-scene composition, video editing, video extension

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `prompt` | string | No | - | Text prompt with `@Image1`, `@Video1`, `@Audio1` references. Supports scene cuts and timestamps for pacing control. |
| `task` | string | No | `"reference"` | `"reference"`, `"editing"`, `"extension"` or `"auto"` (see below) |
| `image_urls` | list\<string\> | No | - | Up to 30 reference images. JPG, PNG, WebP, BMP, TIFF, GIF, HEIC, HEIF, max 30 MB each |
| `video_urls` | list\<string\> | No | - | Up to 10 reference videos. MP4 or MOV, 1.8-30.2s each, 30.2s combined, max 200 MB each |
| `audio_urls` | list\<string\> | No | - | Up to 10 audio files. MP3 or WAV, 1.8-30.2s each, 30.2s combined, max 15 MB each |
| `resolution` | string | No | `"720p"` | `"480p"`, `"720p"`, `"1080p"`, `"4k"` |
| `duration` | string | No | `"auto"` | `"auto"` or `"4"` through `"30"` seconds |
| `aspect_ratio` | string | No | `"auto"` | `"auto"`, `"21:9"`, `"16:9"`, `"4:3"`, `"1:1"`, `"3:4"`, `"9:16"` |
| `generate_audio` | boolean | No | `true` | Generate synchronized audio including sound effects, ambient sounds, and lip-synced speech |
| `draft` | boolean | No | `false` | Generate a 480p draft and return a `draft_id` |
| `seed` | integer | No | - | Random seed for reproducibility |
| `output_format` | string | No | `"mp4"` | `"mp4"` or `"mov"` |
| `codec` | string | No | `"auto"` | `"auto"`, `"H264"`, `"H265"` |
| `bitrate_mode` | string | No | `"standard"` | `"standard"` or `"high"` |
| `return_last_frame` | boolean | No | `false` | Also return the last frame as an image |
| `end_user_id` | string | No | - | Unique identifier for end-user tracking |

**Task types:**
- `reference` - use the supplied media as guidance for a new video
- `editing` - modify a reference video (`aspect_ratio` and `duration` are set to `auto`)
- `extension` - continue a reference video (`aspect_ratio` is set to `auto`). A single extension video can be up to 120 seconds; the last 30.2 seconds are sent to the model.
- `auto` - the model decides the task from the prompt and references

> Total files across all modalities must not exceed 50. Reference videos must be 300-6,000 px per side, aspect ratio 0.4-2.5, 24-60 FPS.

#### Character-Consistent Generation

```python
# Use an image reference to maintain character identity across scenes
result = fal_client.subscribe(
    "bytedance/seedance-2.5/us/reference-to-video",
    arguments={
        "prompt": "@Image1 walks confidently down a neon-lit city street at night, camera tracking alongside. Cut scene to @Image1 stepping into a crowded ramen bar, steam rising from the counter.",
        "image_urls": ["https://example.com/character-reference.jpg"],
        "resolution": "1080p",
        "duration": "15",
        "aspect_ratio": "16:9",
        "generate_audio": True,
    },
)
```

#### Style Transfer

```python
# Apply the visual style of a reference image to generated video
result = fal_client.subscribe(
    "bytedance/seedance-2.5/us/reference-to-video",
    arguments={
        "prompt": "A bustling Tokyo street scene at night in the style of @Image1, neon reflections on wet pavement.",
        "image_urls": ["https://example.com/art-style-reference.jpg"],
        "resolution": "1080p",
        "duration": "10",
        "aspect_ratio": "21:9",
        "generate_audio": True,
    },
)
```

#### Lip-Sync with Audio Reference

```python
# Generate a talking-head video with lip-synced speech from an audio reference
result = fal_client.subscribe(
    "bytedance/seedance-2.5/us/reference-to-video",
    arguments={
        "prompt": "@Image1 speaks directly to the camera in a bright modern office, natural head movement and hand gestures, lip-synced to @Audio1.",
        "image_urls": ["https://example.com/speaker.jpg"],
        "audio_urls": ["https://example.com/speech.mp3"],
        "resolution": "1080p",
        "duration": "auto",
        "aspect_ratio": "9:16",
    },
)
```

#### Motion Transfer from Video Reference

```python
# Transfer motion from a reference video onto a character from an image
result = fal_client.subscribe(
    "bytedance/seedance-2.5/us/reference-to-video",
    arguments={
        "prompt": "@Image1 performs the dance from @Video1 on a rooftop at golden hour, matching every step and the camera movement.",
        "image_urls": ["https://example.com/dancer.jpg"],
        "video_urls": ["https://example.com/dance-reference.mp4"],
        "resolution": "1080p",
        "duration": "auto",
        "aspect_ratio": "9:16",
        "generate_audio": True,
    },
)
```

#### Video Editing

```python
# Edit an existing video: change wardrobe, setting, lighting or objects
result = fal_client.subscribe(
    "bytedance/seedance-2.5/us/reference-to-video",
    arguments={
        "task": "editing",
        "prompt": "Change the bottle in @Video1 from amber glass to emerald green glass. Keep the camera move, lighting and everything else identical.",
        "video_urls": ["https://example.com/product-shot.mp4"],
        "resolution": "1080p",
    },
)
```

#### Video Extension

```python
# Continue an existing video from where it ends
result = fal_client.subscribe(
    "bytedance/seedance-2.5/us/reference-to-video",
    arguments={
        "task": "extension",
        "prompt": "Continue @Video1: the surfer rides the wave into the shallows, steps off the board and waves to friends on the beach.",
        "video_urls": ["https://example.com/surf-clip.mp4"],
        "resolution": "1080p",
        "duration": "10",
        "generate_audio": True,
    },
)
```

#### Multi-Scene Composition with Scene Cuts

```python
# Use scene cuts and timestamps in the prompt to control pacing and transitions
result = fal_client.subscribe(
    "bytedance/seedance-2.5/us/reference-to-video",
    arguments={
        "prompt": "Wide shot: @Image1 stands on a cliff edge overlooking a stormy sea, coat flapping in the wind. At 8 seconds, cut scene to a close-up of @Image1's face, rain streaking down. At 16 seconds, cut scene to an aerial pull-back revealing a lighthouse in the distance.",
        "image_urls": ["https://example.com/hero.jpg"],
        "resolution": "1080p",
        "duration": "24",
        "aspect_ratio": "21:9",
        "generate_audio": True,
    },
)
```

#### Full Multi-Modal - Images, Video, and Audio Combined

```python
# Combine all modalities: images for character and setting, video for motion, audio for soundtrack
result = fal_client.subscribe(
    "bytedance/seedance-2.5/us/reference-to-video",
    arguments={
        "prompt": "@Image1 dances through @Image2 following the choreography in @Video1, cutting on the beat of @Audio1. Handheld camera, warm practical lighting.",
        "image_urls": [
            "https://example.com/character.jpg",
            "https://example.com/warehouse-set.jpg",
        ],
        "video_urls": ["https://example.com/choreography.mp4"],
        "audio_urls": ["https://example.com/track.mp3"],
        "resolution": "1080p",
        "duration": "auto",
        "aspect_ratio": "16:9",
    },
)
```

---

### Draft Mode

Generate a cheap 480p preview first, then complete only the take you like at 1080p or 4K. Set `draft: true` on text to video, image to video or reference to video; the response includes a `draft_id`, valid for 14 days and only for the account that made it.

**Model ID:** `bytedance/seedance-2.5/us/draft/complete`

| Parameter | Type | Required | Default | Description |
|---|---|---|---|---|
| `draft_id` | string | Yes | - | The `draft_id` returned by a generation with `draft: true` |
| `resolution` | string | No | `"1080p"` | `"1080p"` or `"4k"` |
| `output_format` | string | No | `"mp4"` | `"mp4"` or `"mov"` |
| `codec` | string | No | `"auto"` | `"auto"`, `"H264"`, `"H265"` |

```python
# 1. Draft at 480p
draft = fal_client.subscribe(
    "bytedance/seedance-2.5/us/text-to-video",
    arguments={
        "prompt": "A jet ski carves a wide arc across turquoise water, spray catching the afternoon sun, drone shot pulling back.",
        "duration": "10",
        "aspect_ratio": "16:9",
        "draft": True,
    },
)

# 2. Complete the same shot at 4K
final = fal_client.subscribe(
    "bytedance/seedance-2.5/us/draft/complete",
    arguments={
        "draft_id": draft["draft_id"],
        "resolution": "4k",
    },
)

print(final["video"]["url"])
```

---

## Prompt Guide

Writing good Seedance 2.5 prompts follows a simple structure: **Subject + Action + Camera + Scene/Lighting + Style**. Aim for 50-150 words. Be specific about camera movements ("slow dolly push in" not "camera moves forward") and always include lighting - it has the biggest single impact on output quality.

**Tips:**
- Use "Cut scene to..." or timestamps ("At 10 seconds...") for multi-scene videos up to 30 seconds
- Refer to every reference by its tag (`@Image1`, `@Video1`, `@Audio1`) and say what it is for
- For editing, say what changes and what must stay identical
- Describe camera and subject movement separately to avoid shaky output
- Use draft mode to try several prompts at 480p before completing the best one at 1080p or 4K

### Cinematic / Film

```python
# Cinematic trailer - post-apocalyptic
result = fal_client.subscribe(
    "bytedance/seedance-2.5/us/text-to-video",
    arguments={
        "prompt": "A lone wanderer in a tattered duster walks across a cracked desert highway toward a ruined city skyline. Low-angle tracking shot, dust drifting through shafts of amber sunset light. Cut scene to a close-up of weathered hands tightening a scarf. Anamorphic lens flare, 35mm film grain, muted teal and orange grade.",
        "resolution": "4k",
        "duration": "15",
        "aspect_ratio": "21:9",
        "generate_audio": True,
    },
)
```

```python
# Film noir - detective scene
result = fal_client.subscribe(
    "bytedance/seedance-2.5/us/text-to-video",
    arguments={
        "prompt": "A detective in a fedora lights a cigarette under a flickering streetlamp in the rain. Slow push in on his face as smoke curls upward. Black and white, hard side lighting, deep shadows, wet cobblestones reflecting neon signs. Distant jazz saxophone and rainfall.",
        "resolution": "1080p",
        "duration": "10",
        "aspect_ratio": "16:9",
        "generate_audio": True,
    },
)
```

### Product / Commercial

```python
# Product showcase - smartphone
result = fal_client.subscribe(
    "bytedance/seedance-2.5/us/text-to-video",
    arguments={
        "prompt": "A sleek matte-black smartphone rotates slowly on a reflective glass pedestal. Orbiting camera move, soft gradient studio backdrop, rim lighting tracing the edges, subtle light sweep across the screen. Premium commercial look, shallow depth of field.",
        "resolution": "4k",
        "duration": "8",
        "aspect_ratio": "16:9",
        "generate_audio": True,
    },
)
```

```python
# Food commercial - coffee
result = fal_client.subscribe(
    "bytedance/seedance-2.5/us/text-to-video",
    arguments={
        "prompt": "Macro shot of espresso pouring into a white ceramic cup, crema swirling. Slow motion, warm morning window light, steam rising against a dark background. Cut scene to hands wrapping around the cup. Soft cafe ambience and the hiss of a milk steamer.",
        "resolution": "1080p",
        "duration": "10",
        "aspect_ratio": "9:16",
        "generate_audio": True,
    },
)
```

### Talking Head / Lip-Sync

```python
# Lip-synced speaker with audio reference
result = fal_client.subscribe(
    "bytedance/seedance-2.5/us/reference-to-video",
    arguments={
        "prompt": "@Image1 presents to camera in a sunlit podcast studio, natural expressions and hand gestures, lip-synced to @Audio1. Medium close-up, gentle handheld sway, soft key light.",
        "image_urls": ["https://example.com/host.jpg"],
        "audio_urls": ["https://example.com/intro.mp3"],
        "resolution": "1080p",
        "duration": "auto",
        "aspect_ratio": "9:16",
    },
)
```

### Dance / Music Video

```python
# Dance video with motion transfer and scene cuts
result = fal_client.subscribe(
    "bytedance/seedance-2.5/us/reference-to-video",
    arguments={
        "prompt": "@Image1 performs the choreography from @Video1 in an empty parking garage lit by sodium lamps. At 6 seconds, cut scene to a low-angle shot under strobe lights. Moves land on the beat of @Audio1.",
        "image_urls": ["https://example.com/performer.jpg"],
        "video_urls": ["https://example.com/choreo.mp4"],
        "audio_urls": ["https://example.com/beat.mp3"],
        "resolution": "1080p",
        "duration": "auto",
        "aspect_ratio": "9:16",
    },
)
```

### Nature / Landscape

```python
# Nature timelapse
result = fal_client.subscribe(
    "bytedance/seedance-2.5/us/text-to-video",
    arguments={
        "prompt": "Timelapse of clouds rolling over a snow-capped mountain range as the sun sets, light shifting from gold to deep violet, stars emerging. Static wide shot, crisp detail, gentle wind ambience.",
        "resolution": "4k",
        "duration": "20",
        "aspect_ratio": "21:9",
        "generate_audio": True,
    },
)
```

### Anime / Stylized

```python
# Anime-style scene with style reference
result = fal_client.subscribe(
    "bytedance/seedance-2.5/us/reference-to-video",
    arguments={
        "prompt": "In the art style of @Image1, a girl on a bicycle races a train along a seaside track at sunset, hair streaming, cherry blossom petals swirling. Side tracking shot, cel shading, vivid sky gradients.",
        "image_urls": ["https://example.com/anime-style.jpg"],
        "resolution": "1080p",
        "duration": "10",
        "aspect_ratio": "16:9",
        "generate_audio": True,
    },
)
```

---

## Output Format

All endpoints return the same response structure:

```json
{
  "video": {
    "url": "https://v3b.fal.media/files/output/video.mp4"
  },
  "seed": 42,
  "draft_id": null,
  "last_frame": null
}
```

- `draft_id` is set when the request used `draft: true`
- `last_frame` is set when the request used `return_last_frame: true`

---

## Authentication

Get your API key from [fal.ai/dashboard/keys](https://fal.ai/dashboard/keys) and set it as an environment variable:

```bash
export FAL_KEY="your_fal_api_key"
```

The fal client libraries automatically read `FAL_KEY` from the environment. See [fal.ai authentication docs](https://docs.fal.ai/clients/authentication) for more options.

---

## Examples

Complete runnable examples in Python and JavaScript:

| Example | Python | JavaScript |
|---|---|---|
| Text to Video | [text_to_video.py](examples/text_to_video.py) | [text_to_video.js](examples/text_to_video.js) |
| Image to Video | [image_to_video.py](examples/image_to_video.py) | [image_to_video.js](examples/image_to_video.js) |
| Reference to Video | [reference_to_video.py](examples/reference_to_video.py) | [reference_to_video.js](examples/reference_to_video.js) |
| Draft Mode | [draft_mode.py](examples/draft_mode.py) | [draft_mode.js](examples/draft_mode.js) |

---

## Resources

- [Seedance 2.5 on fal.ai](https://fal.ai/seedance-2.5) - Overview, examples, specs and pricing
- [Seedance 2.5 on US-hosted infrastructure](https://fal.ai/seedance-2.5-us-hosting) - US hosting, contracting and enterprise controls
- [Seedance 2.5 Playground](https://fal.ai/models/bytedance/seedance-2.5/us/text-to-video) - Try it in the browser
- [fal.ai Documentation](https://docs.fal.ai) - Platform docs
- [Python Client](https://docs.fal.ai/clients/python) - `fal-client` reference
- [JavaScript Client](https://docs.fal.ai/clients/javascript) - `@fal-ai/client` reference
- [fal.ai Pricing](https://fal.ai/pricing) - Full pricing details
- [Seedance 2.0 API](https://github.com/fal-ai/seedance-2.0-api) - Docs and examples for the previous version

## Disclaimer

Seedance 2.5 is developed by ByteDance. [fal.ai](https://fal.ai) is an authorized provider of Seedance 2.5 API access. This repository contains documentation and examples for the fal.ai platform. Seedance is a trademark of ByteDance Ltd. For terms of use, see [fal.ai Terms of Service](https://fal.ai/terms).
