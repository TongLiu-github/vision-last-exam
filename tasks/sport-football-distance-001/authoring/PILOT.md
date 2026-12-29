# Validation and pilot status

## Frontier model self-evaluation

The contributor tested GPT-6.2 with **High** reasoning effort. The prompt instructed the model to work offline. The environment did not enforce network isolation, so this pilot cannot establish that web search was disabled.

The model chose clip 2 and estimated 73 m. The contributor's reported prediction was replayed through [the verifier](../tests/test.sh) in a temporary workspace using the updated ±2.50 m rule. This replay used the original prediction without a new model call.

| Model | Prediction | Clip check | Distance check | Reward |
| --- | --- | --- | --- | ---: |
| GPT-6.2 (High) | `{"q1": 2, "q2": 73}` | Fail | Pass | 0 |

The [official result](provenance.md#verification) identifies clip 3 as the longest at 75.35 m. The verifier compares the estimate with that maximum regardless of the selected clip. The absolute error was 2.35 m, within the 2.50 m tolerance. Only the clip choice failed. This result gives no estimate of the actual distance of clip 2 or the reason the model chose it.

## Local checks

| Check | Observed result |
| --- | --- |
| VLE task validator with all three MP4s present | Passed, zero warnings |
| Decode and count frames with FFprobe | 115, 136 and 140 frames at 50 fps, no audio |
| Rebuild from the 720p50 source | All three files matched byte for byte |
| Media staging code with reversed filenames | Preserved the mapping and rejected missing media |
| Reference shell script followed by the verifier | Reward 1 |
| Verifier with no answer file | Reward 0 |
| Eight local test groups and nine VLE robustness probes | Passed with the ±2.50 m rule |

The entrypoint checks ran in temporary local directories. Docker and Harbor trials and a prompt-only control remain outstanding.

## Positioning

D07 Competitive Sports, III. Super-Decoding. The task combines selecting the longest kick with estimating one absolute distance. Unlike an implement released from a hand, the dropped ball receives a short impulse from a moving foot, and the clips omit the outgoing flight.

## Solvability and limits

The last 0.4 seconds of each clip (zero-based frames 95–114, 116–135 and 120–139) show the final approach or swing. A solver can track the ball, hips, plant foot and striking foot, using pitch markings and ball size to estimate scale where visible. The ±2.50 m tolerance defines the scoring window. The pilot alone cannot establish that the visible motion uniquely determines the winning kick and its distance to this precision.

## Shortcut checks for review

The requested numbering retains the original attempt order. Only clip 3 switches to an aerial view near contact. Camera choice, player recognition and familiarity with the event could all influence predictions. Check a text-only baseline and permute the presentation order in a separate controlled trial, remapping the correct index for that trial.

The baseline keeps the original assumptions. Choose one of three clips uniformly and draw an independent distance uniformly from the continuous interval [50, 90] m. The revised inclusive acceptance interval [72.85, 77.85] m spans 5 m of the 40 m range. The exact joint pass probability is (1/3) × (5/40) = 1/24 ≈ **4.17%**, below 5% under this model. A different distance distribution can change that probability.
