/**
 * Seedance 2.5 - Reference to Video (Omni-Modal)
 *
 * The most powerful Seedance 2.5 endpoint. Generate video conditioned on any
 * combination of reference images, videos, and audio, or edit and extend an
 * existing video. Supports character consistency, style transfer, lip-sync,
 * motion transfer, and multi-scene composition.
 *
 * Use @Image1, @Video1, @Audio1 syntax in prompts to reference inputs.
 * Use scene cuts and timestamps in prompts to control pacing.
 *
 * https://fal.ai/models/bytedance/seedance-2.5/us/reference-to-video
 */

import { fal } from "@fal-ai/client";

const ENDPOINT = "bytedance/seedance-2.5/us/reference-to-video";

// -------------------------------------------------------------------
// Example 1: Character-consistent generation with an image reference
// -------------------------------------------------------------------
const result = await fal.subscribe(ENDPOINT, {
  input: {
    prompt: "@Image1 walks confidently down a neon-lit city street at night, camera tracking alongside. Cut scene to @Image1 stepping into a crowded ramen bar, steam rising from the counter.",
    image_urls: ["https://example.com/character-reference.jpg"],
    resolution: "1080p",
    duration: "15",
    aspect_ratio: "16:9",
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

// -------------------------------------------------------------------
// Example 2: Style transfer from a reference image
// -------------------------------------------------------------------
// const result2 = await fal.subscribe(ENDPOINT, {
//   input: {
//     prompt: "A bustling Tokyo street scene at night in the style of @Image1, neon reflections on wet pavement.",
//     image_urls: ["https://example.com/art-style-reference.jpg"],
//     resolution: "1080p",
//     duration: "10",
//     aspect_ratio: "21:9",
//     generate_audio: true,
//   },
// });

// -------------------------------------------------------------------
// Example 3: Lip-sync with an audio reference
// -------------------------------------------------------------------
// const result3 = await fal.subscribe(ENDPOINT, {
//   input: {
//     prompt: "@Image1 speaks directly to the camera in a bright modern office, natural head movement and hand gestures, lip-synced to @Audio1.",
//     image_urls: ["https://example.com/speaker.jpg"],
//     audio_urls: ["https://example.com/speech.mp3"],
//     resolution: "1080p",
//     duration: "auto",
//     aspect_ratio: "9:16",
//   },
// });

// -------------------------------------------------------------------
// Example 4: Motion transfer from a video reference
// -------------------------------------------------------------------
// const result4 = await fal.subscribe(ENDPOINT, {
//   input: {
//     prompt: "@Image1 performs the dance from @Video1 on a rooftop at golden hour, matching every step and the camera movement.",
//     image_urls: ["https://example.com/dancer.jpg"],
//     video_urls: ["https://example.com/dance-reference.mp4"],
//     resolution: "1080p",
//     duration: "auto",
//     aspect_ratio: "9:16",
//     generate_audio: true,
//   },
// });

// -------------------------------------------------------------------
// Example 5: Edit an existing video
// -------------------------------------------------------------------
// const result5 = await fal.subscribe(ENDPOINT, {
//   input: {
//     task: "editing",
//     prompt: "Change the bottle in @Video1 from amber glass to emerald green glass. Keep the camera move, lighting and everything else identical.",
//     video_urls: ["https://example.com/product-shot.mp4"],
//     resolution: "1080p",
//   },
// });

// -------------------------------------------------------------------
// Example 6: Extend an existing video
// -------------------------------------------------------------------
// const result6 = await fal.subscribe(ENDPOINT, {
//   input: {
//     task: "extension",
//     prompt: "Continue @Video1: the surfer rides the wave into the shallows, steps off the board and waves to friends on the beach.",
//     video_urls: ["https://example.com/surf-clip.mp4"],
//     resolution: "1080p",
//     duration: "10",
//     generate_audio: true,
//   },
// });

// -------------------------------------------------------------------
// Example 7: Multi-scene composition with timestamps
// -------------------------------------------------------------------
// const result7 = await fal.subscribe(ENDPOINT, {
//   input: {
//     prompt: "Wide shot: @Image1 stands on a cliff edge overlooking a stormy sea, coat flapping in the wind. At 8 seconds, cut scene to a close-up of @Image1's face, rain streaking down. At 16 seconds, cut scene to an aerial pull-back revealing a lighthouse in the distance.",
//     image_urls: ["https://example.com/hero.jpg"],
//     resolution: "1080p",
//     duration: "24",
//     aspect_ratio: "21:9",
//     generate_audio: true,
//   },
// });

// -------------------------------------------------------------------
// Example 8: Full multi-modal - images, video, and audio combined
// -------------------------------------------------------------------
// const result8 = await fal.subscribe(ENDPOINT, {
//   input: {
//     prompt: "@Image1 dances through @Image2 following the choreography in @Video1, cutting on the beat of @Audio1. Handheld camera, warm practical lighting.",
//     image_urls: [
//           "https://example.com/character.jpg",
//           "https://example.com/warehouse-set.jpg",
//       ],
//     video_urls: ["https://example.com/choreography.mp4"],
//     audio_urls: ["https://example.com/track.mp3"],
//     resolution: "1080p",
//     duration: "auto",
//     aspect_ratio: "16:9",
//   },
// });
