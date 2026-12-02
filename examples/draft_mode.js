/**
 * Seedance 2.5 - Draft Mode
 *
 * Preview a shot at 480p, then complete the take you like at 1080p or 4K.
 * The draft_id is valid for 14 days and only for the account that created it.
 * https://fal.ai/models/bytedance/seedance-2.5/us/draft/complete
 */

import { fal } from "@fal-ai/client";

// Step 1: generate a 480p draft (works on text, image and reference to video)
const draft = await fal.subscribe("bytedance/seedance-2.5/us/text-to-video", {
  input: {
    prompt:
      "A jet ski carves a wide arc across turquoise water, spray catching the afternoon sun, drone shot pulling back to reveal a rocky coastline.",
    duration: "10",
    aspect_ratio: "16:9",
    generate_audio: true,
    draft: true,
  },
});

console.log("Draft preview:", draft.data.video.url);
console.log("Draft ID:", draft.data.draft_id);

// Step 2: complete the same shot at full resolution
const final = await fal.subscribe("bytedance/seedance-2.5/us/draft/complete", {
  input: {
    draft_id: draft.data.draft_id,
    resolution: "4k", // or "1080p"
  },
});

console.log("Final video:", final.data.video.url);
