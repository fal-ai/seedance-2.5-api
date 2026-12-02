/**
 * Seedance 2.5 - Image to Video
 *
 * Animate a static image with realistic motion, physics, and audio.
 * https://fal.ai/models/bytedance/seedance-2.5/us/image-to-video
 */

import { fal } from "@fal-ai/client";

const result = await fal.subscribe("bytedance/seedance-2.5/us/image-to-video", {
  input: {
    prompt:
      "She slowly turns to face the camera, wind catching her hair, soft golden hour light.",
    image_url: "https://example.com/portrait.jpg",
    resolution: "1080p",
    duration: "8",
    generate_audio: true,
  },
  logs: true,
  onQueueUpdate: (update) => {
    if (update.status === "IN_PROGRESS") {
      update.logs.map((log) => log.message).forEach(console.log);
    }
  },
});

console.log("Video URL:", result.data.video.url);
console.log("Seed:", result.data.seed);

// Start-to-end frame transition
// const transition = await fal.subscribe(
//   "bytedance/seedance-2.5/us/image-to-video",
//   {
//     input: {
//       prompt:
//         "Smooth transition from day to night, the sky gradually darkens as city lights turn on.",
//       image_url: "https://example.com/day.jpg",
//       end_image_url: "https://example.com/night.jpg",
//       resolution: "1080p",
//       duration: "10",
//     },
//   }
// );
