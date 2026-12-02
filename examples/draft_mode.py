"""
Seedance 2.5 - Draft Mode

Preview a shot at 480p, then complete the take you like at 1080p or 4K.
The draft_id is valid for 14 days and only for the account that created it.
https://fal.ai/models/bytedance/seedance-2.5/us/draft/complete
"""

import fal_client

# Step 1: generate a 480p draft (works on text, image and reference to video)
draft = fal_client.subscribe(
    "bytedance/seedance-2.5/us/text-to-video",
    arguments={
        "prompt": "A jet ski carves a wide arc across turquoise water, spray catching the afternoon sun, drone shot pulling back to reveal a rocky coastline.",
        "duration": "10",
        "aspect_ratio": "16:9",
        "generate_audio": True,
        "draft": True,
    },
)

print(f"Draft preview: {draft['video']['url']}")
print(f"Draft ID: {draft['draft_id']}")

# Step 2: complete the same shot at full resolution
final = fal_client.subscribe(
    "bytedance/seedance-2.5/us/draft/complete",
    arguments={
        "draft_id": draft["draft_id"],
        "resolution": "4k",  # or "1080p"
    },
)

print(f"Final video: {final['video']['url']}")
