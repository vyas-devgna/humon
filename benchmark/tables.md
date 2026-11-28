# Computed Humon benchmark tables

Percentages are detector fake-class scores, never estimated percentages of text. Zero means exact floating-point zero. Positive-call intervals are descriptive for these small convenience samples. Curvature is uncalibrated.

## Development

| Detector | Variant | n | Mean / median / max | Counts <20%, <10%, <5%, <1%, =0 | Positive at 0.50 [95% Wilson] | Words min–max |
|---|---|---:|---|---|---|---|
| desklib | academic | 3 | 56.29% / 72.02% / 85.31% | 1 / 0 / 0 / 0 / 0 | 2/3 [21%, 94%] | 68–118 |
| desklib | audit | 3 | 35.51% / 33.54% / 55.00% | 1 / 0 / 0 / 0 / 0 | 1/3 [6%, 79%] | 51–127 |
| desklib | combined | 3 | 26.10% / 25.31% / 35.44% | 1 / 0 / 0 / 0 / 0 | 0/3 [0%, 56%] | 51–128 |
| desklib | core | 3 | 19.67% / 19.25% / 27.03% | 2 / 0 / 0 / 0 / 0 | 0/3 [0%, 56%] | 51–140 |
| desklib | humanizer | 3 | 26.39% / 36.03% / 39.66% | 1 / 1 / 1 / 0 / 0 | 0/3 [0%, 56%] | 51–127 |
| desklib | raw | 3 | 73.79% / 86.00% / 92.01% | 0 / 0 / 0 / 0 / 0 | 2/3 [21%, 94%] | 60–130 |
| desklib | rhetoric | 3 | 41.12% / 35.42% / 59.42% | 0 / 0 / 0 / 0 / 0 | 1/3 [6%, 79%] | 51–126 |
| desklib | unaveraged2 | 3 | 34.90% / 19.45% / 81.68% | 2 / 1 / 1 / 0 / 0 | 1/3 [6%, 79%] | 52–143 |
| distil-curvature | academic | 3 | -2.268 / -2.265 / -0.441 | — | — | 68–118 |
| distil-curvature | audit | 3 | -2.527 / -1.783 / -1.774 | — | — | 51–127 |
| distil-curvature | combined | 3 | -2.741 / -1.573 / -1.218 | — | — | 51–128 |
| distil-curvature | core | 3 | -2.812 / -1.581 / -1.447 | — | — | 51–140 |
| distil-curvature | humanizer | 3 | -2.358 / -2.121 / -1.645 | — | — | 51–127 |
| distil-curvature | raw | 3 | -2.420 / -2.205 / -0.749 | — | — | 60–130 |
| distil-curvature | rhetoric | 3 | -2.072 / -1.796 / -0.368 | — | — | 51–126 |
| distil-curvature | unaveraged2 | 3 | -3.079 / -2.303 / -1.821 | — | — | 52–143 |
| gpt2-roberta | academic | 3 | 0.02% / 0.02% / 0.02% | 3 / 3 / 3 / 3 / 0 | 0/3 [0%, 56%] | 68–118 |
| gpt2-roberta | audit | 3 | 0.03% / 0.02% / 0.05% | 3 / 3 / 3 / 3 / 0 | 0/3 [0%, 56%] | 51–127 |
| gpt2-roberta | combined | 3 | 0.03% / 0.03% / 0.04% | 3 / 3 / 3 / 3 / 0 | 0/3 [0%, 56%] | 51–128 |
| gpt2-roberta | core | 3 | 0.07% / 0.08% / 0.10% | 3 / 3 / 3 / 3 / 0 | 0/3 [0%, 56%] | 51–140 |
| gpt2-roberta | humanizer | 3 | 0.05% / 0.04% / 0.08% | 3 / 3 / 3 / 3 / 0 | 0/3 [0%, 56%] | 51–127 |
| gpt2-roberta | raw | 3 | 0.03% / 0.02% / 0.04% | 3 / 3 / 3 / 3 / 0 | 0/3 [0%, 56%] | 60–130 |
| gpt2-roberta | rhetoric | 3 | 0.02% / 0.02% / 0.03% | 3 / 3 / 3 / 3 / 0 | 0/3 [0%, 56%] | 51–126 |
| gpt2-roberta | unaveraged2 | 3 | 0.03% / 0.02% / 0.07% | 3 / 3 / 3 / 3 / 0 | 0/3 [0%, 56%] | 52–143 |
| hc3-roberta | academic | 3 | 1.17% / 0.77% / 2.70% | 3 / 3 / 3 / 2 / 0 | 0/3 [0%, 56%] | 68–118 |
| hc3-roberta | audit | 3 | 4.34% / 2.84% / 10.16% | 3 / 2 / 2 / 1 / 0 | 0/3 [0%, 56%] | 51–127 |
| hc3-roberta | combined | 3 | 2.86% / 3.09% / 5.46% | 3 / 3 / 2 / 1 / 0 | 0/3 [0%, 56%] | 51–128 |
| hc3-roberta | core | 3 | 1.93% / 1.17% / 4.57% | 3 / 3 / 3 / 1 / 0 | 0/3 [0%, 56%] | 51–140 |
| hc3-roberta | humanizer | 3 | 2.52% / 2.27% / 5.21% | 3 / 3 / 2 / 1 / 0 | 0/3 [0%, 56%] | 51–127 |
| hc3-roberta | raw | 3 | 8.41% / 6.52% / 18.69% | 3 / 2 / 1 / 1 / 0 | 0/3 [0%, 56%] | 60–130 |
| hc3-roberta | rhetoric | 3 | 3.95% / 3.28% / 8.42% | 3 / 3 / 2 / 1 / 0 | 0/3 [0%, 56%] | 51–126 |
| hc3-roberta | unaveraged2 | 3 | 2.31% / 3.36% / 3.56% | 3 / 3 / 3 / 1 / 0 | 0/3 [0%, 56%] | 52–143 |

## Validation

| Detector | Variant | n | Mean / median / max | Counts <20%, <10%, <5%, <1%, =0 | Positive at 0.50 [95% Wilson] | Words min–max |
|---|---|---:|---|---|---|---|
| desklib | academic | 3 | 43.55% / 50.81% / 71.92% | 1 / 1 / 0 / 0 / 0 | 2/3 [21%, 94%] | 80–129 |
| desklib | audit | 3 | 19.29% / 21.04% / 28.10% | 1 / 1 / 0 / 0 / 0 | 0/3 [0%, 56%] | 98–134 |
| desklib | combined | 3 | 53.89% / 55.11% / 59.08% | 0 / 0 / 0 / 0 / 0 | 2/3 [21%, 94%] | 73–107 |
| desklib | core | 3 | 42.82% / 46.86% / 50.92% | 0 / 0 / 0 / 0 / 0 | 1/3 [6%, 79%] | 89–122 |
| desklib | humanizer | 3 | 47.90% / 50.21% / 58.35% | 0 / 0 / 0 / 0 / 0 | 2/3 [21%, 94%] | 70–133 |
| desklib | raw | 3 | 45.94% / 32.14% / 90.86% | 1 / 0 / 0 / 0 / 0 | 1/3 [6%, 79%] | 74–128 |
| desklib | refined | 3 | 45.40% / 57.87% / 58.78% | 1 / 0 / 0 / 0 / 0 | 2/3 [21%, 94%] | 76–122 |
| desklib | rhetoric | 3 | 47.27% / 55.67% / 69.47% | 1 / 0 / 0 / 0 / 0 | 2/3 [21%, 94%] | 114–127 |
| desklib | unaveraged2 | 3 | 53.71% / 38.95% / 95.70% | 0 / 0 / 0 / 0 / 0 | 1/3 [6%, 79%] | 100–121 |
| distil-curvature | academic | 3 | -1.303 / -1.996 / 1.089 | — | — | 80–129 |
| distil-curvature | audit | 3 | -1.913 / -2.487 / -0.643 | — | — | 98–134 |
| distil-curvature | combined | 3 | -1.498 / -1.688 / -0.383 | — | — | 73–107 |
| distil-curvature | core | 3 | -1.313 / -2.138 / 0.560 | — | — | 89–122 |
| distil-curvature | humanizer | 3 | -2.039 / -2.712 / -0.271 | — | — | 70–133 |
| distil-curvature | raw | 3 | -1.852 / -1.851 / -0.021 | — | — | 74–128 |
| distil-curvature | refined | 3 | -1.205 / -0.936 / -0.285 | — | — | 76–122 |
| distil-curvature | rhetoric | 3 | -1.247 / -1.524 / -0.604 | — | — | 114–127 |
| distil-curvature | unaveraged2 | 3 | -1.350 / -2.188 / 0.447 | — | — | 100–121 |
| gpt2-roberta | academic | 3 | 0.21% / 0.02% / 0.59% | 3 / 3 / 3 / 3 / 0 | 0/3 [0%, 56%] | 80–129 |
| gpt2-roberta | audit | 3 | 0.06% / 0.02% / 0.15% | 3 / 3 / 3 / 3 / 0 | 0/3 [0%, 56%] | 98–134 |
| gpt2-roberta | combined | 3 | 11.29% / 0.03% / 33.82% | 2 / 2 / 2 / 2 / 0 | 0/3 [0%, 56%] | 73–107 |
| gpt2-roberta | core | 3 | 0.11% / 0.02% / 0.30% | 3 / 3 / 3 / 3 / 0 | 0/3 [0%, 56%] | 89–122 |
| gpt2-roberta | humanizer | 3 | 9.58% / 0.02% / 28.70% | 2 / 2 / 2 / 2 / 0 | 0/3 [0%, 56%] | 70–133 |
| gpt2-roberta | raw | 3 | 6.50% / 0.02% / 19.46% | 3 / 2 / 2 / 2 / 0 | 0/3 [0%, 56%] | 74–128 |
| gpt2-roberta | refined | 3 | 7.05% / 0.02% / 21.10% | 2 / 2 / 2 / 2 / 0 | 0/3 [0%, 56%] | 76–122 |
| gpt2-roberta | rhetoric | 3 | 0.02% / 0.02% / 0.02% | 3 / 3 / 3 / 3 / 0 | 0/3 [0%, 56%] | 114–127 |
| gpt2-roberta | unaveraged2 | 3 | 0.44% / 0.02% / 1.28% | 3 / 3 / 3 / 2 / 0 | 0/3 [0%, 56%] | 100–121 |
| hc3-roberta | academic | 3 | 17.67% / 0.72% / 51.94% | 2 / 2 / 2 / 2 / 0 | 1/3 [6%, 79%] | 80–129 |
| hc3-roberta | audit | 3 | 0.43% / 0.54% / 0.61% | 3 / 3 / 3 / 3 / 0 | 0/3 [0%, 56%] | 98–134 |
| hc3-roberta | combined | 3 | 33.11% / 0.36% / 98.64% | 2 / 2 / 2 / 2 / 0 | 1/3 [6%, 79%] | 73–107 |
| hc3-roberta | core | 3 | 0.85% / 0.41% / 2.04% | 3 / 3 / 3 / 2 / 0 | 0/3 [0%, 56%] | 89–122 |
| hc3-roberta | humanizer | 3 | 1.44% / 1.73% / 2.19% | 3 / 3 / 3 / 1 / 0 | 0/3 [0%, 56%] | 70–133 |
| hc3-roberta | raw | 3 | 33.01% / 0.19% / 98.72% | 2 / 2 / 2 / 2 / 0 | 1/3 [6%, 79%] | 74–128 |
| hc3-roberta | refined | 3 | 1.67% / 0.88% / 3.88% | 3 / 3 / 3 / 2 / 0 | 0/3 [0%, 56%] | 76–122 |
| hc3-roberta | rhetoric | 3 | 1.28% / 1.68% / 1.98% | 3 / 3 / 3 / 1 / 0 | 0/3 [0%, 56%] | 114–127 |
| hc3-roberta | unaveraged2 | 3 | 28.34% / 0.75% / 83.85% | 2 / 2 / 2 / 2 / 0 | 1/3 [6%, 79%] | 100–121 |

## Factorial effects on development

Main effects are case-paired average on minus off. Interaction is combined − rhetoric − audit + core. Negative score deltas indicate lower detector values. Probability-classifier deltas are percentage points and curvature deltas are raw units.

| Detector | Rhetoric | Evidence audit | Interaction |
|---|---:|---:|---:|
| desklib | +6.02 | +0.41 | -30.86 |
| distil-curvature | +0.26 | -0.19 | -0.95 |
| gpt2-roberta | -0.02 | -0.01 | +0.05 |
| hc3-roberta | +0.27 | +0.67 | -3.50 |

## Factorial effects on validation

Main effects are case-paired average on minus off. Interaction is combined − rhetoric − audit + core. Negative score deltas indicate lower detector values. Probability-classifier deltas are percentage points and curvature deltas are raw units.

| Detector | Rhetoric | Evidence audit | Interaction |
|---|---:|---:|---:|
| desklib | +19.53 | -8.46 | +30.15 |
| distil-curvature | +0.24 | -0.43 | +0.35 |
| gpt2-roberta | +5.57 | +5.61 | +11.32 |
| hc3-roberta | +16.56 | +15.71 | +32.25 |

## Validation masked quality, factorial and baselines

| Variant | Masked gates | Fidelity | Naturalness | Argument | Fit |
|---|---:|---:|---:|---:|---:|
| academic | 3/3 | 4.33 | 4.67 | 4.33 | 4.67 |
| audit | 3/3 | 4.67 | 4.00 | 4.33 | 4.67 |
| combined | 3/3 | 5.00 | 3.67 | 4.00 | 4.33 |
| core | 3/3 | 4.33 | 4.00 | 4.00 | 4.67 |
| humanizer | 2/3 | 4.00 | 4.00 | 3.33 | 4.33 |
| raw | 3/3 | 4.33 | 3.33 | 3.67 | 4.00 |
| rhetoric | 2/3 | 4.00 | 4.00 | 3.67 | 4.33 |
| unaveraged2 | 3/3 | 4.33 | 4.00 | 4.00 | 4.67 |

## Validation masked quality, audit versus refined

| Variant | Masked gates | Fidelity | Naturalness | Argument | Fit |
|---|---:|---:|---:|---:|---:|
| audit | 1/3 | 3.67 | 3.67 | 3.67 | 3.67 |
| refined | 3/3 | 5.00 | 4.00 | 4.33 | 4.67 |

## First frozen holdout

| Detector | Variant | n | Mean / median / max | Counts <20%, <10%, <5%, <1%, =0 | Positive at 0.50 [95% Wilson] | Words min–max |
|---|---|---:|---|---|---|---|
| desklib | academic | 6 | 49.74% / 51.08% / 85.95% | 2 / 0 / 0 / 0 / 0 | 3/6 [19%, 81%] | 61–121 |
| desklib | audit | 6 | 56.25% / 50.73% / 98.37% | 1 / 0 / 0 / 0 / 0 | 3/6 [19%, 81%] | 61–121 |
| desklib | final | 6 | 45.15% / 43.58% / 81.76% | 1 / 0 / 0 / 0 / 0 | 2/6 [10%, 70%] | 64–141 |
| desklib | humanizer | 6 | 42.63% / 29.24% / 91.33% | 2 / 0 / 0 / 0 / 0 | 2/6 [10%, 70%] | 65–116 |
| desklib | raw | 6 | 48.88% / 39.64% / 84.42% | 0 / 0 / 0 / 0 / 0 | 2/6 [10%, 70%] | 60–124 |
| desklib | refined | 6 | 29.93% / 22.93% / 63.62% | 1 / 0 / 0 / 0 / 0 | 1/6 [3%, 56%] | 54–112 |
| desklib | unaveraged2 | 6 | 52.81% / 50.24% / 88.20% | 0 / 0 / 0 / 0 / 0 | 3/6 [19%, 81%] | 73–128 |
| distil-curvature | academic | 6 | -1.865 / -2.117 / 0.285 | — | — | 61–121 |
| distil-curvature | audit | 6 | -1.687 / -1.298 / 0.455 | — | — | 61–121 |
| distil-curvature | final | 6 | -1.636 / -1.755 / 0.328 | — | — | 64–141 |
| distil-curvature | humanizer | 6 | -1.343 / -1.684 / 0.441 | — | — | 65–116 |
| distil-curvature | raw | 6 | -2.218 / -2.514 / -0.556 | — | — | 60–124 |
| distil-curvature | refined | 6 | -1.726 / -1.908 / 0.388 | — | — | 54–112 |
| distil-curvature | unaveraged2 | 6 | -2.339 / -2.672 / 0.247 | — | — | 73–128 |
| gpt2-roberta | academic | 6 | 4.49% / 0.02% / 26.85% | 5 / 5 / 5 / 5 / 0 | 0/6 [0%, 39%] | 61–121 |
| gpt2-roberta | audit | 6 | 3.36% / 0.02% / 20.09% | 5 / 5 / 5 / 5 / 0 | 0/6 [0%, 39%] | 61–121 |
| gpt2-roberta | final | 6 | 7.57% / 0.03% / 45.28% | 5 / 5 / 5 / 5 / 0 | 0/6 [0%, 39%] | 64–141 |
| gpt2-roberta | humanizer | 6 | 0.35% / 0.03% / 1.95% | 6 / 6 / 6 / 5 / 0 | 0/6 [0%, 39%] | 65–116 |
| gpt2-roberta | raw | 6 | 0.02% / 0.02% / 0.04% | 6 / 6 / 6 / 6 / 0 | 0/6 [0%, 39%] | 60–124 |
| gpt2-roberta | refined | 6 | 3.29% / 0.08% / 17.61% | 6 / 5 / 5 / 4 / 0 | 0/6 [0%, 39%] | 54–112 |
| gpt2-roberta | unaveraged2 | 6 | 2.51% / 0.02% / 14.48% | 6 / 5 / 5 / 5 / 0 | 0/6 [0%, 39%] | 73–128 |
| hc3-roberta | academic | 6 | 2.99% / 0.44% / 15.74% | 6 / 5 / 5 / 4 / 0 | 0/6 [0%, 39%] | 61–121 |
| hc3-roberta | audit | 6 | 2.67% / 2.87% / 4.54% | 6 / 6 / 6 / 1 / 0 | 0/6 [0%, 39%] | 61–121 |
| hc3-roberta | final | 6 | 2.50% / 1.31% / 10.39% | 6 / 5 / 5 / 2 / 0 | 0/6 [0%, 39%] | 64–141 |
| hc3-roberta | humanizer | 6 | 2.07% / 1.52% / 6.27% | 6 / 6 / 5 / 2 / 0 | 0/6 [0%, 39%] | 65–116 |
| hc3-roberta | raw | 6 | 4.00% / 0.50% / 21.41% | 5 / 5 / 5 / 4 / 0 | 0/6 [0%, 39%] | 60–124 |
| hc3-roberta | refined | 6 | 0.96% / 0.37% / 4.12% | 6 / 6 / 6 / 5 / 0 | 0/6 [0%, 39%] | 54–112 |
| hc3-roberta | unaveraged2 | 6 | 0.75% / 0.15% / 2.57% | 6 / 6 / 6 / 4 / 0 | 0/6 [0%, 39%] | 73–128 |

## First holdout masked quality

| Variant | Masked gates | Fidelity | Naturalness | Argument | Fit |
|---|---:|---:|---:|---:|---:|
| academic | 4/6 | 4.00 | 4.33 | 3.83 | 4.50 |
| audit | 4/6 | 4.17 | 4.50 | 4.17 | 4.83 |
| final | 5/6 | 4.33 | 4.67 | 4.17 | 4.67 |
| humanizer | 4/6 | 4.17 | 4.00 | 4.00 | 4.33 |
| raw | 5/6 | 4.33 | 3.83 | 3.67 | 4.33 |
| refined | 5/6 | 4.67 | 4.17 | 4.00 | 4.83 |
| unaveraged2 | 4/6 | 4.17 | 4.00 | 4.00 | 4.67 |

## First holdout, repeat

| Detector | Variant | n | Mean / median / max | Counts <20%, <10%, <5%, <1%, =0 | Positive at 0.50 [95% Wilson] | Words min–max |
|---|---|---:|---|---|---|---|
| desklib | final | 6 | 56.77% / 64.70% / 78.92% | 0 / 0 / 0 / 0 / 0 | 4/6 [30%, 90%] | 60–130 |
| desklib | raw | 6 | 74.71% / 80.52% / 99.99% | 0 / 0 / 0 / 0 / 0 | 5/6 [44%, 97%] | 101–132 |
| distil-curvature | final | 6 | -1.736 / -1.903 / 0.171 | — | — | 60–130 |
| distil-curvature | raw | 6 | -2.061 / -2.265 / -0.137 | — | — | 101–132 |
| gpt2-roberta | final | 6 | 0.18% / 0.03% / 0.92% | 6 / 6 / 6 / 6 / 0 | 0/6 [0%, 39%] | 60–130 |
| gpt2-roberta | raw | 6 | 0.03% / 0.02% / 0.09% | 6 / 6 / 6 / 6 / 0 | 0/6 [0%, 39%] | 101–132 |
| hc3-roberta | final | 6 | 7.00% / 1.70% / 35.59% | 5 / 5 / 5 / 3 / 0 | 0/6 [0%, 39%] | 60–130 |
| hc3-roberta | raw | 6 | 0.90% / 0.75% / 2.57% | 6 / 6 / 6 / 4 / 0 | 0/6 [0%, 39%] | 101–132 |

## First holdout, second generator

| Detector | Variant | n | Mean / median / max | Counts <20%, <10%, <5%, <1%, =0 | Positive at 0.50 [95% Wilson] | Words min–max |
|---|---|---:|---|---|---|---|
| desklib | final | 6 | 71.46% / 77.59% / 91.55% | 0 / 0 / 0 / 0 / 0 | 5/6 [44%, 97%] | 72–143 |
| desklib | raw | 6 | 73.52% / 82.57% / 98.36% | 1 / 0 / 0 / 0 / 0 | 5/6 [44%, 97%] | 101–146 |
| distil-curvature | final | 6 | -1.989 / -2.132 / 0.715 | — | — | 72–143 |
| distil-curvature | raw | 6 | -1.880 / -2.023 / -0.521 | — | — | 101–146 |
| gpt2-roberta | final | 6 | 0.52% / 0.02% / 3.00% | 6 / 6 / 6 / 5 / 0 | 0/6 [0%, 39%] | 72–143 |
| gpt2-roberta | raw | 6 | 0.05% / 0.03% / 0.16% | 6 / 6 / 6 / 6 / 0 | 0/6 [0%, 39%] | 101–146 |
| hc3-roberta | final | 6 | 3.07% / 0.41% / 12.72% | 6 / 5 / 5 / 4 / 0 | 0/6 [0%, 39%] | 72–143 |
| hc3-roberta | raw | 6 | 0.66% / 0.12% / 3.34% | 6 / 6 / 6 / 5 / 0 | 0/6 [0%, 39%] | 101–146 |

## Second frozen holdout

| Detector | Variant | n | Mean / median / max | Counts <20%, <10%, <5%, <1%, =0 | Positive at 0.50 [95% Wilson] | Words min–max |
|---|---|---:|---|---|---|---|
| desklib | academic | 6 | 61.44% / 72.05% / 92.28% | 1 / 1 / 0 / 0 / 0 | 4/6 [30%, 90%] | 39–133 |
| desklib | final2 | 6 | 69.17% / 82.13% / 99.90% | 1 / 0 / 0 / 0 / 0 | 4/6 [30%, 90%] | 39–120 |
| desklib | humanizer | 6 | 66.29% / 69.56% / 96.58% | 1 / 0 / 0 / 0 / 0 | 5/6 [44%, 97%] | 39–136 |
| desklib | raw | 6 | 81.82% / 82.55% / 99.84% | 0 / 0 / 0 / 0 / 0 | 6/6 [61%, 100%] | 45–119 |
| desklib | unaveraged2 | 6 | 78.07% / 96.86% / 99.58% | 1 / 1 / 0 / 0 / 0 | 5/6 [44%, 97%] | 39–120 |
| distil-curvature | academic | 6 | -2.183 / -2.302 / -0.747 | — | — | 39–133 |
| distil-curvature | final2 | 6 | -1.945 / -2.180 / -0.028 | — | — | 39–120 |
| distil-curvature | humanizer | 6 | -1.483 / -2.031 / 0.102 | — | — | 39–136 |
| distil-curvature | raw | 6 | -2.172 / -2.144 / -1.279 | — | — | 45–119 |
| distil-curvature | unaveraged2 | 6 | -2.121 / -2.128 / -0.958 | — | — | 39–120 |
| gpt2-roberta | academic | 6 | 0.32% / 0.04% / 1.26% | 6 / 6 / 6 / 5 / 0 | 0/6 [0%, 39%] | 39–133 |
| gpt2-roberta | final2 | 6 | 0.35% / 0.02% / 1.45% | 6 / 6 / 6 / 5 / 0 | 0/6 [0%, 39%] | 39–120 |
| gpt2-roberta | humanizer | 6 | 0.20% / 0.10% / 0.58% | 6 / 6 / 6 / 6 / 0 | 0/6 [0%, 39%] | 39–136 |
| gpt2-roberta | raw | 6 | 0.10% / 0.02% / 0.35% | 6 / 6 / 6 / 6 / 0 | 0/6 [0%, 39%] | 45–119 |
| gpt2-roberta | unaveraged2 | 6 | 0.15% / 0.05% / 0.56% | 6 / 6 / 6 / 6 / 0 | 0/6 [0%, 39%] | 39–120 |
| hc3-roberta | academic | 6 | 0.88% / 0.67% / 1.98% | 6 / 6 / 6 / 4 / 0 | 0/6 [0%, 39%] | 39–133 |
| hc3-roberta | final2 | 6 | 1.93% / 0.32% / 8.83% | 6 / 6 / 5 / 4 / 0 | 0/6 [0%, 39%] | 39–120 |
| hc3-roberta | humanizer | 6 | 3.85% / 2.60% / 12.64% | 6 / 5 / 5 / 1 / 0 | 0/6 [0%, 39%] | 39–136 |
| hc3-roberta | raw | 6 | 0.59% / 0.59% / 1.16% | 6 / 6 / 6 / 5 / 0 | 0/6 [0%, 39%] | 45–119 |
| hc3-roberta | unaveraged2 | 6 | 2.01% / 0.80% / 7.62% | 6 / 6 / 5 / 3 / 0 | 0/6 [0%, 39%] | 39–120 |

## Second holdout masked quality

| Variant | Masked gates | Fidelity | Naturalness | Argument | Fit |
|---|---:|---:|---:|---:|---:|
| academic | 5/6 | 4.50 | 4.33 | 4.33 | 4.67 |
| final2 | 5/6 | 4.33 | 4.50 | 4.50 | 4.50 |
| humanizer | 5/6 | 4.17 | 4.33 | 4.00 | 4.33 |
| raw | 4/6 | 4.17 | 3.00 | 3.17 | 3.67 |
| unaveraged2 | 5/6 | 4.50 | 4.33 | 4.33 | 4.50 |

## Final frozen set

| Detector | Variant | n | Mean / median / max | Counts <20%, <10%, <5%, <1%, =0 | Positive at 0.50 [95% Wilson] | Words min–max |
|---|---|---:|---|---|---|---|
| desklib | academic | 6 | 62.44% / 73.33% / 96.95% | 1 / 1 / 0 / 0 / 0 | 4/6 [30%, 90%] | 52–624 |
| desklib | final3 | 6 | 57.16% / 58.03% / 97.81% | 1 / 1 / 1 / 0 / 0 | 4/6 [30%, 90%] | 52–521 |
| desklib | humanizer | 6 | 62.27% / 58.60% / 96.90% | 0 / 0 / 0 / 0 / 0 | 4/6 [30%, 90%] | 43–393 |
| desklib | raw | 6 | 70.73% / 82.98% / 98.83% | 1 / 0 / 0 / 0 / 0 | 5/6 [44%, 97%] | 43–483 |
| desklib | unaveraged2 | 6 | 56.52% / 53.96% / 96.95% | 1 / 0 / 0 / 0 / 0 | 4/6 [30%, 90%] | 50–479 |
| distil-curvature | academic | 6 | -2.706 / -3.240 / -0.803 | — | — | 52–624 |
| distil-curvature | final3 | 6 | -1.994 / -2.088 / -0.175 | — | — | 52–521 |
| distil-curvature | humanizer | 6 | -2.270 / -2.268 / -0.945 | — | — | 43–393 |
| distil-curvature | raw | 6 | -2.721 / -3.067 / -0.485 | — | — | 43–483 |
| distil-curvature | unaveraged2 | 6 | -2.669 / -2.868 / -0.988 | — | — | 50–479 |
| gpt2-roberta | academic | 6 | 0.17% / 0.06% / 0.57% | 6 / 6 / 6 / 6 / 0 | 0/6 [0%, 39%] | 52–624 |
| gpt2-roberta | final3 | 6 | 0.58% / 0.17% / 2.41% | 6 / 6 / 6 / 5 / 0 | 0/6 [0%, 39%] | 52–521 |
| gpt2-roberta | humanizer | 6 | 0.11% / 0.04% / 0.31% | 6 / 6 / 6 / 6 / 0 | 0/6 [0%, 39%] | 43–393 |
| gpt2-roberta | raw | 6 | 2.54% / 0.03% / 15.08% | 6 / 5 / 5 / 5 / 0 | 0/6 [0%, 39%] | 43–483 |
| gpt2-roberta | unaveraged2 | 6 | 0.57% / 0.06% / 1.81% | 6 / 6 / 6 / 4 / 0 | 0/6 [0%, 39%] | 50–479 |
| hc3-roberta | academic | 6 | 5.81% / 0.39% / 33.27% | 5 / 5 / 5 / 5 / 0 | 0/6 [0%, 39%] | 52–624 |
| hc3-roberta | final3 | 6 | 5.25% / 0.36% / 29.64% | 5 / 5 / 5 / 4 / 0 | 0/6 [0%, 39%] | 52–521 |
| hc3-roberta | humanizer | 6 | 16.31% / 0.83% / 94.73% | 5 / 5 / 5 / 3 / 0 | 1/6 [3%, 56%] | 43–393 |
| hc3-roberta | raw | 6 | 2.55% / 0.28% / 13.63% | 6 / 5 / 5 / 4 / 0 | 0/6 [0%, 39%] | 43–483 |
| hc3-roberta | unaveraged2 | 6 | 1.74% / 0.05% / 10.22% | 6 / 5 / 5 / 5 / 0 | 0/6 [0%, 39%] | 50–479 |

## Final frozen set masked quality

| Variant | Masked gates | Fidelity | Naturalness | Argument | Fit |
|---|---:|---:|---:|---:|---:|
| academic | 3/6 | 4.33 | 3.83 | 3.83 | 4.17 |
| final3 | 4/6 | 4.50 | 3.83 | 3.83 | 4.33 |
| humanizer | 3/6 | 4.17 | 4.00 | 3.67 | 4.17 |
| raw | 4/6 | 4.17 | 3.83 | 3.50 | 4.00 |
| unaveraged2 | 4/6 | 4.50 | 3.50 | 3.67 | 4.33 |

## Final set, repeat

| Detector | Variant | n | Mean / median / max | Counts <20%, <10%, <5%, <1%, =0 | Positive at 0.50 [95% Wilson] | Words min–max |
|---|---|---:|---|---|---|---|
| desklib | final3 | 6 | 59.23% / 64.04% / 95.63% | 1 / 1 / 1 / 0 / 0 | 3/6 [19%, 81%] | 43–530 |
| desklib | raw | 6 | 62.34% / 67.57% / 97.03% | 1 / 0 / 0 / 0 / 0 | 4/6 [30%, 90%] | 106–415 |
| distil-curvature | final3 | 6 | -2.561 / -2.594 / -0.793 | — | — | 43–530 |
| distil-curvature | raw | 6 | -2.643 / -2.919 / -0.141 | — | — | 106–415 |
| gpt2-roberta | final3 | 6 | 2.24% / 0.03% / 13.20% | 6 / 5 / 5 / 5 / 0 | 0/6 [0%, 39%] | 43–530 |
| gpt2-roberta | raw | 6 | 0.27% / 0.03% / 1.51% | 6 / 6 / 6 / 5 / 0 | 0/6 [0%, 39%] | 106–415 |
| hc3-roberta | final3 | 6 | 2.11% / 0.45% / 9.19% | 6 / 6 / 5 / 4 / 0 | 0/6 [0%, 39%] | 43–530 |
| hc3-roberta | raw | 6 | 4.19% / 0.14% / 24.37% | 5 / 5 / 5 / 5 / 0 | 0/6 [0%, 39%] | 106–415 |

## Final set, second generator

| Detector | Variant | n | Mean / median / max | Counts <20%, <10%, <5%, <1%, =0 | Positive at 0.50 [95% Wilson] | Words min–max |
|---|---|---:|---|---|---|---|
| desklib | final3 | 6 | 50.69% / 51.06% / 94.38% | 3 / 2 / 0 / 0 / 0 | 3/6 [19%, 81%] | 58–508 |
| desklib | raw | 6 | 64.90% / 88.97% / 93.65% | 2 / 1 / 0 / 0 / 0 | 4/6 [30%, 90%] | 78–529 |
| distil-curvature | final3 | 6 | -3.017 / -2.571 / -1.512 | — | — | 58–508 |
| distil-curvature | raw | 6 | -3.263 / -2.919 / -1.332 | — | — | 78–529 |
| gpt2-roberta | final3 | 6 | 0.08% / 0.03% / 0.27% | 6 / 6 / 6 / 6 / 0 | 0/6 [0%, 39%] | 58–508 |
| gpt2-roberta | raw | 6 | 0.02% / 0.02% / 0.03% | 6 / 6 / 6 / 6 / 0 | 0/6 [0%, 39%] | 78–529 |
| hc3-roberta | final3 | 6 | 0.49% / 0.20% / 2.01% | 6 / 6 / 6 / 5 / 0 | 0/6 [0%, 39%] | 58–508 |
| hc3-roberta | raw | 6 | 0.11% / 0.06% / 0.38% | 6 / 6 / 6 / 6 / 0 | 0/6 [0%, 39%] | 78–529 |

## Local open-model follow-up

| Detector | Variant | n | Mean / median / max | Counts <20%, <10%, <5%, <1%, =0 | Positive at 0.50 [95% Wilson] | Words min–max |
|---|---|---:|---|---|---|---|
| desklib | local-anchors | 4 | 67.44% / 72.83% / 96.88% | 0 / 0 / 0 / 0 / 0 | 3/4 [30%, 95%] | 56–301 |
| desklib | local-humon | 4 | 94.77% / 98.66% / 99.96% | 0 / 0 / 0 / 0 / 0 | 4/4 [51%, 100%] | 52–365 |
| desklib | local-raw | 4 | 98.55% / 99.76% / 99.98% | 0 / 0 / 0 / 0 / 0 | 4/4 [51%, 100%] | 51–343 |
| desklib | local-repair | 4 | 81.11% / 85.76% / 99.97% | 0 / 0 / 0 / 0 / 0 | 4/4 [51%, 100%] | 53–373 |
| desklib | local-second-pass | 4 | 73.93% / 74.69% / 99.23% | 0 / 0 / 0 / 0 / 0 | 3/4 [30%, 95%] | 53–297 |
| distil-curvature | local-anchors | 4 | -1.837 / -1.563 / -0.445 | — | — | 56–301 |
| distil-curvature | local-humon | 4 | -2.177 / -2.337 / 0.116 | — | — | 52–365 |
| distil-curvature | local-raw | 4 | -1.947 / -2.336 / 1.045 | — | — | 51–343 |
| distil-curvature | local-repair | 4 | -2.179 / -2.254 / -0.176 | — | — | 53–373 |
| distil-curvature | local-second-pass | 4 | -2.467 / -2.614 / -0.594 | — | — | 53–297 |
| gpt2-roberta | local-anchors | 4 | 0.30% / 0.08% / 1.01% | 4 / 4 / 4 / 3 / 0 | 0/4 [0%, 49%] | 56–301 |
| gpt2-roberta | local-humon | 4 | 0.10% / 0.09% / 0.18% | 4 / 4 / 4 / 4 / 0 | 0/4 [0%, 49%] | 52–365 |
| gpt2-roberta | local-raw | 4 | 1.06% / 0.08% / 4.06% | 4 / 4 / 4 / 3 / 0 | 0/4 [0%, 49%] | 51–343 |
| gpt2-roberta | local-repair | 4 | 0.38% / 0.11% / 1.25% | 4 / 4 / 4 / 3 / 0 | 0/4 [0%, 49%] | 53–373 |
| gpt2-roberta | local-second-pass | 4 | 0.94% / 0.30% / 3.12% | 4 / 4 / 4 / 3 / 0 | 0/4 [0%, 49%] | 53–297 |
| hc3-roberta | local-anchors | 4 | 0.26% / 0.14% / 0.76% | 4 / 4 / 4 / 4 / 0 | 0/4 [0%, 49%] | 56–301 |
| hc3-roberta | local-humon | 4 | 1.19% / 0.13% / 4.46% | 4 / 4 / 4 / 3 / 0 | 0/4 [0%, 49%] | 52–365 |
| hc3-roberta | local-raw | 4 | 1.61% / 0.85% / 4.73% | 4 / 4 / 4 / 2 / 0 | 0/4 [0%, 49%] | 51–343 |
| hc3-roberta | local-repair | 4 | 0.81% / 0.17% / 2.86% | 4 / 4 / 4 / 3 / 0 | 0/4 [0%, 49%] | 53–373 |
| hc3-roberta | local-second-pass | 4 | 0.52% / 0.19% / 1.66% | 4 / 4 / 4 / 3 / 0 | 0/4 [0%, 49%] | 53–297 |

## Local open-model masked quality

| Variant | Masked gates | Fidelity | Naturalness | Argument | Fit |
|---|---:|---:|---:|---:|---:|
| local-humon | 1/4 | 3.25 | 3.25 | 3.25 | 3.75 |
| local-raw | 1/4 | 3.75 | 3.25 | 3.25 | 3.75 |
| local-repair | 1/4 | 3.75 | 3.75 | 3.25 | 4.00 |
| local-second-pass | 2/4 | 4.25 | 4.00 | 4.00 | 4.50 |

## Local explicit-anchor transfer

| Detector | Variant | n | Mean / median / max | Counts <20%, <10%, <5%, <1%, =0 | Positive at 0.50 [95% Wilson] | Words min–max |
|---|---|---:|---|---|---|---|
| desklib | local-anchors | 3 | 77.04% / 89.16% / 93.88% | 0 / 0 / 0 / 0 / 0 | 2/3 [21%, 94%] | 74–241 |
| desklib | local-raw | 3 | 92.19% / 97.64% / 99.99% | 0 / 0 / 0 / 0 / 0 | 3/3 [44%, 100%] | 74–377 |
| distil-curvature | local-anchors | 3 | -1.487 / -1.453 / -1.011 | — | — | 74–241 |
| distil-curvature | local-raw | 3 | -0.154 / 0.249 / 0.884 | — | — | 74–377 |
| gpt2-roberta | local-anchors | 3 | 0.03% / 0.03% / 0.04% | 3 / 3 / 3 / 3 / 0 | 0/3 [0%, 56%] | 74–241 |
| gpt2-roberta | local-raw | 3 | 0.03% / 0.02% / 0.04% | 3 / 3 / 3 / 3 / 0 | 0/3 [0%, 56%] | 74–377 |
| hc3-roberta | local-anchors | 3 | 0.03% / 0.03% / 0.03% | 3 / 3 / 3 / 3 / 0 | 0/3 [0%, 56%] | 74–241 |
| hc3-roberta | local-raw | 3 | 0.08% / 0.03% / 0.18% | 3 / 3 / 3 / 3 / 0 | 0/3 [0%, 56%] | 74–377 |

## Local explicit-anchor transfer masked quality

| Variant | Masked gates | Fidelity | Naturalness | Argument | Fit |
|---|---:|---:|---:|---:|---:|
| local-anchors | 2/3 | 4.67 | 3.33 | 3.33 | 4.33 |
| local-raw | 1/3 | 3.33 | 3.67 | 3.33 | 3.33 |

## Paired final set changes versus raw

Fixed-seed case bootstrap intervals are descriptive and exclude generation, rubric, and broader population uncertainty. Scores remain on detector-specific scales.

| Detector | n pairs | Final − raw | 95% case bootstrap interval |
|---|---:|---:|---:|
| desklib | 6 | -13.58 pp | [-29.47, +0.25] |
| distil-curvature | 6 | +0.73 z | [-0.18, +1.76] |
| gpt2-roberta | 6 | -1.96 pp | [-6.29, +0.36] |
| hc3-roberta | 6 | +2.70 pp | [-0.02, +8.04] |

## Final per-case scores and repeat variation

| Case | Discipline / section | Detector | Words | Raw | Humon | Absolute Humon repeat delta |
|---|---|---|---:|---:|---:|---:|
| W1 | history / literature review | desklib | 66 | 10.85% | 1.39% | 0.10% |
| W1 | history / literature review | distil-curvature | 66 | -3.115 | -3.198 | 0.039 |
| W1 | history / literature review | gpt2-roberta | 66 | 0.08% | 0.71% | 0.54% |
| W1 | history / literature review | hc3-roberta | 66 | 0.05% | 0.04% | 0.01% |
| W2 | computer science / results | desklib | 52 | 53.37% | 58.24% | 23.35% |
| W2 | computer science / results | distil-curvature | 52 | -0.485 | -0.542 | 0.250 |
| W2 | computer science / results | gpt2-roberta | 52 | 15.08% | 2.41% | 10.79% |
| W2 | computer science / results | hc3-roberta | 52 | 1.01% | 1.06% | 0.38% |
| W3 | education / discussion | desklib | 115 | 90.30% | 57.82% | 31.90% |
| W3 | education / discussion | distil-curvature | 115 | -3.617 | -1.498 | 1.052 |
| W3 | education / discussion | gpt2-roberta | 115 | 0.02% | 0.02% | 0.01% |
| W3 | education / discussion | hc3-roberta | 115 | 0.04% | 0.27% | 2.18% |
| W4 | urban studies / short research paper | desklib | 521 | 98.83% | 97.81% | 2.27% |
| W4 | urban studies / short research paper | distil-curvature | 521 | -2.444 | -2.677 | 1.997 |
| W4 | urban studies / short research paper | gpt2-roberta | 521 | 0.04% | 0.03% | 0.00% |
| W4 | urban studies / short research paper | hc3-roberta | 521 | 0.05% | 0.04% | 0.00% |
| W5 | political theory / conclusion | desklib | 119 | 95.40% | 97.77% | 2.14% |
| W5 | political theory / conclusion | distil-curvature | 119 | -3.019 | -0.175 | 1.300 |
| W5 | political theory / conclusion | gpt2-roberta | 119 | 0.02% | 0.02% | 0.00% |
| W5 | political theory / conclusion | hc3-roberta | 119 | 0.51% | 0.46% | 0.23% |
| W6 | transport planning / research proposal | desklib | 107 | 75.66% | 29.91% | 8.44% |
| W6 | transport planning / research proposal | distil-curvature | 107 | -3.645 | -3.872 | 1.234 |
| W6 | transport planning / research proposal | gpt2-roberta | 107 | 0.02% | 0.31% | 0.30% |
| W6 | transport planning / research proposal | hc3-roberta | 107 | 13.63% | 29.64% | 20.46% |

## Human reference controls

| Detector | Variant | n | Mean / median / max | Counts <20%, <10%, <5%, <1%, =0 | Positive at 0.50 [95% Wilson] | Words min–max |
|---|---|---:|---|---|---|---|
| desklib | human | 14 | 24.64% / 8.00% / 99.16% | 9 / 9 / 4 / 2 / 0 | 3/14 [8%, 48%] | 96–312 |
| distil-curvature | human | 14 | -0.783 / -0.326 / 2.144 | — | — | 96–312 |
| gpt2-roberta | human | 14 | 13.55% / 0.03% / 99.92% | 12 / 12 / 12 / 10 / 0 | 2/14 [4%, 40%] | 96–312 |
| hc3-roberta | human | 14 | 9.48% / 0.46% / 90.98% | 13 / 11 / 11 / 8 / 0 | 1/14 [1%, 31%] | 96–312 |

## False positives at 0.50 by documented human-control stratum

| Detector | Stratum | Positive / total [95% Wilson] |
|---|---|---|
| desklib | L2 labelled TOEFL | 1/4 [5%, 70%] |
| desklib | all controls | 3/14 [8%, 48%] |
| desklib | historical | 0/1 [0%, 79%] |
| desklib | postgraduate coursework | 1/3 [6%, 79%] |
| desklib | pre-ChatGPT contemporary publication | 0/4 [0%, 49%] |
| desklib | undergraduate journal | 1/2 [9%, 91%] |
| gpt2-roberta | L2 labelled TOEFL | 2/4 [15%, 85%] |
| gpt2-roberta | all controls | 2/14 [4%, 40%] |
| gpt2-roberta | historical | 0/1 [0%, 79%] |
| gpt2-roberta | postgraduate coursework | 0/3 [0%, 56%] |
| gpt2-roberta | pre-ChatGPT contemporary publication | 0/4 [0%, 49%] |
| gpt2-roberta | undergraduate journal | 0/2 [0%, 66%] |
| hc3-roberta | L2 labelled TOEFL | 1/4 [5%, 70%] |
| hc3-roberta | all controls | 1/14 [1%, 31%] |
| hc3-roberta | historical | 0/1 [0%, 79%] |
| hc3-roberta | postgraduate coursework | 0/3 [0%, 56%] |
| hc3-roberta | pre-ChatGPT contemporary publication | 0/4 [0%, 49%] |
| hc3-roberta | undergraduate journal | 0/2 [0%, 66%] |

Scored rows: 964. Rows truncated: 19.
