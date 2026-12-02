"""
Seedance 2.5 - Image to Video

Animate a static image with realistic motion, physics, and audio.
https://fal.ai/models/bytedance/seedance-2.5/us/image-to-video
"""

import fal_client


def on_queue_update(update):
    if isinstance(update, fal_client.InProgress):
        for log in update.logs:
            print(log["message"])


# Animate a single image
result = fal_client.subscribe(
    "bytedance/seedance-2.5/us/image-to-video",
    arguments={
        "prompt": "She slowly turns to face the camera, wind catching her hair, soft golden hour light.",
        "image_url": "https://example.com/portrait.jpg",
        "resolution": "1080p",
        "duration": "8",
        "generate_audio": True,
    },
    with_logs=True,
    on_queue_update=on_queue_update,
)

print(f"Video URL: {result['video']['url']}")
print(f"Seed: {result['seed']}")


# Start-to-end frame transition
# result = fal_client.subscribe(
#     "bytedance/seedance-2.5/us/image-to-video",
#     arguments={
#         "prompt": "Smooth transition from day to night, the sky gradually darkens as city lights turn on.",
#         "image_url": "https://example.com/day.jpg",
#         "end_image_url": "https://example.com/night.jpg",
#         "resolution": "1080p",
#         "duration": "10",
#     },
# )

