Four photographs, `/workspace/images/q1.png` to `q4.png`, each show one wild bird. Identify the species of the bird in each photograph.

Use only these images and offline computation.

Write a UTF-8 JSON object to `/workspace/answer.json` (at most 4096 bytes) with exactly this structure:

```json
{
  "species": {
    "q1": "<species>",
    "q2": "<species>",
    "q3": "<species>",
    "q4": "<species>"
  }
}
```

Give one species per image, as its English common name or its scientific binomial. Do not give a genus or family alone, and do not list alternatives. Letter case, apostrophes, hyphens and extra spaces are ignored.

The score is 1 only if all four species are correct, otherwise 0.
