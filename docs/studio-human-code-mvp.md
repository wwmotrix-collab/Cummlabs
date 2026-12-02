# STUDIO — Human Code episode 001

## What is automated
1. GitHub Actions checks out the public repository.
2. Pillow generates ten original 1920×1080 editorial motion-graphic cards and a 1280×720 thumbnail.
3. Edge TTS creates a prototype Portuguese narration and timed SRT captions.
4. FFmpeg combines the cards, narration and burned-in subtitles into H.264/AAC MP4.
5. GitHub Actions uploads the MP4, thumbnail, audio and VTT as a 14-day artifact.

## How to launch from a smartphone
1. Open https://github.com/wwmotrix-collab/Cummlabs/actions/workflows/render-human-code.yml
2. Tap Run workflow.
3. Keep voice as pt-BR-FranciscaNeural for the prototype.
4. Start the run and wait for the green check.
5. Open the completed run and download the artifact human-code-episode-001-review.
6. Review the MP4 and checklist before uploading manually to YouTube.

## Important limitations
- The first render is a slideshow of original custom motion-graphic cards, not a finished documentary with licensed stock footage. The hybrid style is typography, diagrams and editorial scene design.
- Edge TTS is an external service and this workflow does not guarantee availability, commercial-use rights or a stable voice. Verify terms before monetization; replace with a properly licensed voice if needed.
- The GitHub runner and Actions minutes are subject to GitHub plan quotas and service availability. Public-repository standard runners have included usage rules that can change.
- No automatic YouTube publishing is configured. Human approval is mandatory.
- The workflow runs on push to episode files and manually; review the Actions result after the first commit.
