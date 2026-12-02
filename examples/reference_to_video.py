"""
Seedance 2.5 - Reference to Video (Omni-Modal)

The most powerful Seedance 2.5 endpoint. Generate video conditioned on any
combination of reference images, videos, and audio, or edit and extend an
existing video. Supports character consistency, style transfer, lip-sync,
motion transfer, and multi-scene composition.

Use @Image1, @Video1, @Audio1 syntax in prompts to reference inputs.
Use scene cuts and timestamps in prompts to control pacing.

https://fal.ai/models/bytedance/seedance-2.5/us/reference-to-video
"""

import fal_client

ENDPOINT = "bytedance/seedance-2.5/us/reference-to-video"


def on_queue_update(update):
    if isinstance(update, fal_client.InProgress):
        for log in update.logs:
            print(log["message"])


# -------------------------------------------------------------------
# Example 1: Character-consistent generation with an image reference
# -------------------------------------------------------------------
result = fal_client.subscribe(
    ENDPOINT,
    arguments={
        "prompt": "@Image1 walks confidently down a neon-lit city street at night, camera tracking alongside. Cut scene to @Image1 stepping into a crowded ramen bar, steam rising from the counter.",
        "image_urls": ["https://example.com/character-reference.jpg"],
        "resolution": "1080p",
        "duration": "15",
        "aspect_ratio": "16:9",
        "generate_audio": True,
    },
    with_logs=True,
    on_queue_update=on_queue_update,
)

print(f"Video URL: {result['video']['url']}")
print(f"Seed: {result['seed']}")


# -------------------------------------------------------------------
# Example 2: Style transfer from a reference image
# -------------------------------------------------------------------
# result = fal_client.subscribe(
#     ENDPOINT,
#     arguments={
#         "prompt": "A bustling Tokyo street scene at night in the style of @Image1, neon reflections on wet pavement.",
#         "image_urls": ["https://example.com/art-style-reference.jpg"],
#         "resolution": "1080p",
#         "duration": "10",
#         "aspect_ratio": "21:9",
#         "generate_audio": True,
#     },
# )


# -------------------------------------------------------------------
# Example 3: Lip-sync with an audio reference
# -------------------------------------------------------------------
# result = fal_client.subscribe(
#     ENDPOINT,
#     arguments={
#         "prompt": "@Image1 speaks directly to the camera in a bright modern office, natural head movement and hand gestures, lip-synced to @Audio1.",
#         "image_urls": ["https://example.com/speaker.jpg"],
#         "audio_urls": ["https://example.com/speech.mp3"],
#         "resolution": "1080p",
#         "duration": "auto",
#         "aspect_ratio": "9:16",
#     },
# )


# -------------------------------------------------------------------
# Example 4: Motion transfer from a video reference
# -------------------------------------------------------------------
# result = fal_client.subscribe(
#     ENDPOINT,
#     arguments={
#         "prompt": "@Image1 performs the dance from @Video1 on a rooftop at golden hour, matching every step and the camera movement.",
#         "image_urls": ["https://example.com/dancer.jpg"],
#         "video_urls": ["https://example.com/dance-reference.mp4"],
#         "resolution": "1080p",
#         "duration": "auto",
#         "aspect_ratio": "9:16",
#         "generate_audio": True,
#     },
# )


# -------------------------------------------------------------------
# Example 5: Edit an existing video
# -------------------------------------------------------------------
# result = fal_client.subscribe(
#     ENDPOINT,
#     arguments={
#         "task": "editing",
#         "prompt": "Change the bottle in @Video1 from amber glass to emerald green glass. Keep the camera move, lighting and everything else identical.",
#         "video_urls": ["https://example.com/product-shot.mp4"],
#         "resolution": "1080p",
#     },
# )


# -------------------------------------------------------------------
# Example 6: Extend an existing video
# -------------------------------------------------------------------
# result = fal_client.subscribe(
#     ENDPOINT,
#     arguments={
#         "task": "extension",
#         "prompt": "Continue @Video1: the surfer rides the wave into the shallows, steps off the board and waves to friends on the beach.",
#         "video_urls": ["https://example.com/surf-clip.mp4"],
#         "resolution": "1080p",
#         "duration": "10",
#         "generate_audio": True,
#     },
# )


# -------------------------------------------------------------------
# Example 7: Multi-scene composition with timestamps
# -------------------------------------------------------------------
# result = fal_client.subscribe(
#     ENDPOINT,
#     arguments={
#         "prompt": "Wide shot: @Image1 stands on a cliff edge overlooking a stormy sea, coat flapping in the wind. At 8 seconds, cut scene to a close-up of @Image1's face, rain streaking down. At 16 seconds, cut scene to an aerial pull-back revealing a lighthouse in the distance.",
#         "image_urls": ["https://example.com/hero.jpg"],
#         "resolution": "1080p",
#         "duration": "24",
#         "aspect_ratio": "21:9",
#         "generate_audio": True,
#     },
# )


# -------------------------------------------------------------------
# Example 8: Full multi-modal - images, video, and audio combined
# -------------------------------------------------------------------
# result = fal_client.subscribe(
#     ENDPOINT,
#     arguments={
#         "prompt": "@Image1 dances through @Image2 following the choreography in @Video1, cutting on the beat of @Audio1. Handheld camera, warm practical lighting.",
#         "image_urls": [
#             "https://example.com/character.jpg",
#             "https://example.com/warehouse-set.jpg",
#         ],
#         "video_urls": ["https://example.com/choreography.mp4"],
#         "audio_urls": ["https://example.com/track.mp3"],
#         "resolution": "1080p",
#         "duration": "auto",
#         "aspect_ratio": "16:9",
#     },
# )
