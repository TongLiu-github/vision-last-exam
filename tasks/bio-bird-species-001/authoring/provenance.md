# Bird photograph provenance

The four labels in [`tests/gt.json`](../tests/gt.json) follow the species identifications reported in eBird for the source photographs. The contributor supplied the source links, dates and localities below. The linked images show the original framing, and the task PNGs include added noise.

## Source records

| Task image | Species recorded by eBird | Cornell photo and catalog link | Observation date | Locality |
| --- | --- | --- | --- | --- |
| [q1.png](../environment/assets/q1.png) | [Marsh Tit](https://ebird.org/species/martit2) (*Poecile palustris*) | [Photo](https://cdn.download.ams.birds.cornell.edu/api/v2/asset/256539571/640) · [ML256539571](https://macaulaylibrary.org/asset/256539571) | 9 Dec 2012 | Tomakomai--Tomakomai Experimental Forest, Tomakomai, Hokkaido, Japan |
| [q2.png](../environment/assets/q2.png) | [Willow Tit](https://ebird.org/species/wiltit1) (*Poecile montanus*) | [Photo](https://cdn.download.ams.birds.cornell.edu/api/v2/asset/86388621/900) · [ML86388621](https://macaulaylibrary.org/asset/86388621) | 14 Feb 2018 | Karuizawa--Owners Hill Karuizawa, Karuizawa, Nagano, Japan |
| [q3.png](../environment/assets/q3.png) | [Blyth's Reed Warbler](https://ebird.org/species/blrwar1) (*Acrocephalus dumetorum*) | [Photo](https://cdn.download.ams.birds.cornell.edu/api/v2/asset/81345741/480) · [ML81345741](https://macaulaylibrary.org/asset/81345741) | 9 Jan 2018 | Valley School, Bengaluru Urban, Karnataka, India |
| [q4.png](../environment/assets/q4.png) | [Richard's Pipit](https://ebird.org/species/ricpip1) (*Anthus richardi*) | [Photo](https://cdn.download.ams.birds.cornell.edu/api/v2/asset/615824659/480) · [ML615824659](https://macaulaylibrary.org/asset/615824659) | 9 Mar 2024 | Nahsholim Beach חוף נחשולים, Haifa, Israel |

## Basis for the labels

The species assignments predate the task and come from the source observations. [eBird archives checklist media in the Macaulay Library](https://support.ebird.org/en/support/solutions/articles/48000825713). The asset numbers let reviewers locate individual photographs, while the observation dates and localities help distinguish records of the same species. [eBird's review process](https://support.ebird.org/en/support/solutions/articles/48000795278) allows potential misidentifications to be flagged. No separate expert review of these four records is claimed.

## How to trace each image

Compare each task PNG with the linked photograph using the bird's pose and the surrounding branches. These details establish which photograph was used. The species label comes from its source record.

- **q1** — The bird hangs head down among snow-covered twigs, with its tail pointing to the upper left. The [eBird Marsh Tit gallery](https://ebird.org/species/martit2) includes image ML256539571.
- **q2** — The bill points upward and to the left. A vertical twig rises behind the head and the tail extends toward the lower right.
- **q3** — The bird faces left on a reddish diagonal stem. The [eBird species account](https://ebird.org/species/blrwar1) credits Albin Jacob and links ML81345741 to [checklist S41784471](https://ebird.org/checklist/S41784471).
- **q4** — The bird faces right above low foliage, with its tail extending to the left against a blue-gray background.

The solver receives only the four PNGs and the task instructions. The dates, localities and source links are for reviewers. The verifier accepts the English common name or scientific binomial for each record and requires all four answers to match.
