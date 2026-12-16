# CodeMotion Studio

A free, code-first animation and video production toolkit for documentary, anime, cinematic, and explainer videos.

## Project status

**Stage:** Foundation / initial scaffold  
**Rendering target:** 1920x1080, 24 fps, H.264 MP4  
**First benchmark:** 10 seconds, 240 rendered frames, Blender CPU render  
**Later target:** 4K output after the 1080p pipeline is validated

## Principles

- Free and open-source tooling only.
- Reproducible builds through GitHub Actions.
- Render real frames; never substitute a slideshow or placeholder for a render.
- Validate frame count, dimensions, frame rate, duration, and video decoding.
- Keep animation engines modular so one project can combine 2D, 3D, motion graphics, and VFX.
- No paid APIs, automatic production deployment, or secret credentials in the repository.

## Planned architecture

- **Project Director:** reads project configuration and coordinates jobs.
- **Scene Builder:** validates scene descriptions and assembles timelines.
- **Animation Engines:** Blender (3D), Motion Canvas / Three.js (2D and web-based motion), Manim (educational visuals).
- **Camera & Effects:** camera movement, lighting, compositing, transitions, and effects.
- **Timeline & Audio:** shot ordering, timing, narration, music, and sound effects.
- **Renderer & Encoder:** deterministic frame rendering and FFmpeg H.264 encoding.
- **Quality Control:** checks output metadata, frame count, decode integrity, and artifact presence.

## Initial implementation sequence

1. Establish project configuration, schemas, and automated tests.
2. Add a manually triggered GitHub Actions workflow.
3. Render a simple 10-second Blender benchmark on CPU.
4. Verify the 240 frames and encoded MP4.
5. Add 2D/motion-graphics and VFX engines incrementally.
6. Add anime-oriented workflows and audio/storytelling tools.
7. Optimize and validate 4K rendering.

## Safety and cost

GitHub Actions usage is subject to the account's current included limits. Workflows are manual-only initially. Do not add paid services or deploy anything automatically.

## Current limitation

This repository is being scaffolded incrementally. A feature is not considered complete until its code, tests, workflow run, and output artifact have been verified.
