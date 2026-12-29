# Validation and pilot status

## Local checks

| Check | Observed result |
| --- | --- |
| VLE task validator with all three MP4s present | Passed, zero warnings |
| Decode and count frames with FFprobe | 115, 136 and 140 frames at 50 fps, no audio |
| Rebuild from the 720p50 source | All three files matched byte for byte |
| Media staging code with reversed filenames | Preserved the mapping and rejected missing media |
| Reference shell script followed by the verifier | Reward 1 |
| Verifier with no answer file | Reward 0 |
| Eight local test groups and seven VLE robustness probes | Passed |

The entrypoint checks ran in temporary local directories. Docker and Harbor trials are outstanding. No blind prompt-only or airgapped frontier-model result is claimed. Record the model, reasoning effort, isolation settings, prediction, verifier report and failure analysis for each actual pilot.

## Positioning

D07 Competitive Sports, III. Super-Decoding. The task combines selecting the longest kick with estimating one absolute distance. Unlike an implement released from a hand, the dropped ball receives a short impulse from a moving foot, and the clips omit the outgoing flight.

## Solvability and limits

The last 0.4 seconds of each clip (zero-based frames 95–114, 116–135 and 120–139) show the final approach or swing. A solver can track the ball, hips, plant foot and striking foot, using pitch markings and ball size to estimate scale where visible. The official results establish a unique winner, but the clips leave launch speed, spin and the wind component along the flight path uncertain. The ±3 m tolerance is a task design choice whose attainability still needs independent testing.

## Shortcut checks for review

The requested numbering retains the original attempt order. Only clip 3 switches to an aerial view near contact. Camera choice, player recognition and familiarity with the event could all influence predictions. Check a text-only baseline and permute the presentation order in a separate controlled trial, remapping the correct index for that trial.

Selecting the clip uniformly succeeds with probability 1/3. If the distance is guessed independently and uniformly over the continuous interval from 50 to 90 m, the 6 m acceptance window gives a joint probability of (1/3) × (6/40) = 5%. This example reaches the 5% threshold without falling below it. Other distance priors can give different results.
