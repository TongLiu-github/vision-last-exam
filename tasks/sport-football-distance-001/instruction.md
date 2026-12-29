# Which kick went farthest?

The same goalkeeper makes three drop kicks on an outdoor grass pitch. Each silent clip shows the approach and ends near foot–ball contact. Camera angles vary. All three clips are 1280×720 at 50 frames per second.

| Clip number | File |
| --- | --- |
| 1 | `/workspace/01.mp4` |
| 2 | `/workspace/02.mp4` |
| 3 | `/workspace/03.mp4` |

The sky was partly cloudy, with no visible rain. A separate shot of a pitch-side meter showed about 24 °C. The estimated wind speed was 1.4–1.7 m/s, assuming the meter was set to metres per second. Treat both readings as approximate. Wind direction and conditions at the instant of each kick are unknown.

Use only these clips, this description and offline computation.

1. **q1** — Which clip shows the kick with the greatest measured distance?
2. **q2** — How far did that kick travel, in metres? Estimate the distance along the ground from the kicking line to the ball’s first landing. Exclude any bounce or roll.

## Answer and scoring

Write a regular UTF-8 JSON file at `/workspace/answer.json` (maximum 4096 bytes). Use exactly the two keys below, each once. Replace the placeholders with numbers.

```text
{
  "q1": <clip number>,
  "q2": <distance in metres>
}
```

Use a JSON integer (1, 2 or 3) for `q1` and a finite, nonnegative JSON number for `q2`. Do not quote the numbers or include units. Key names are exact, including whitespace.

The score is **1** only if the clip number is correct **and** the distance estimate is within **±3.00 m** of the official longest distance, including both endpoints. The verifier compares values before rounding. All other submissions score **0**.
