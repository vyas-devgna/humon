# Reproduce the evaluation

The archived generations and judgments are included. Use them to rebuild the results without making new calls to a writing model. Refer to the [evaluation](evaluation.md) for task design, comparator adaptations, fidelity gates, and limitations.

## Rebuild the tables

Run from the repository root with Python 3.12 or later.

```sh
python benchmark/summarize.py > /tmp/humon-tables.md
diff -u benchmark/tables.md /tmp/humon-tables.md
python benchmark/frontier.py
```

The [frozen scores](../benchmark/scores.csv) identify the case, variant, generator, detector revision, score type, thresholded label, word count, token count, and any truncation. The raw benchmark passages and masked judgments are kept in the [generation records](../benchmark/generations/) and [judgment records](../benchmark/judgments/).

## Rerun local detectors

This replay downloads public model weights at their pinned revisions and scores archived text on the local machine. Allow a few gigabytes of storage. The packaged records are the exact reference for comparisons. New hardware and numerical libraries can produce small score changes.

```sh
python3.12 -m venv /tmp/humon-venv
/tmp/humon-venv/bin/pip install --index-url https://download.pytorch.org/whl/cpu 'torch==2.8.0'
/tmp/humon-venv/bin/pip install 'transformers==4.57.6' 'huggingface-hub==0.36.2' 'numpy==2.2.6' 'safetensors==0.6.2' requests beautifulsoup4

HF_HOME=/tmp/humon-weights HF_HUB_DISABLE_XET=1 /tmp/humon-venv/bin/python \
  benchmark/score.py /tmp/humon-rescore.csv --generations benchmark/generations
```

Use `--offline` after caching the checkpoint files. Use `--models` with any of `gpt2-roberta`, `hc3-roberta`, `desklib`, or `distil-curvature` to scope a replay. The two RoBERTa scores and Desklib score are fake-class scores. The DistilGPT‑2 comparison is an uncalibrated curvature statistic with a different scale.

## Rebuild the human controls

The repository includes the [provenance and hashes](../benchmark/human-controls.json) and the reported measurements. Retrieve the source text locally for a control-inclusive replay.

```sh
git clone https://github.com/Weixin-Liang/ChatGPT-Detector-Bias.git /tmp/humon-liang
git -C /tmp/humon-liang checkout 1d05ed8242d4694a0ed7b73a79c52be8864470f9
curl --fail --location 'https://llds.ling-phil.ox.ac.uk/llds/xmlui/bitstream/handle/20.500.14106/2539/2539.zip?sequence=4&isAllowed=y' -o /tmp/humon-bawe.zip
/tmp/humon-venv/bin/python benchmark/controls.py \
  --cache /tmp/humon-human-cache --bawe /tmp/humon-bawe.zip \
  --liang /tmp/humon-liang --local-text /tmp/humon-human.json \
  --manifest /tmp/humon-human-manifest.json

HF_HOME=/tmp/humon-weights /tmp/humon-venv/bin/python \
  benchmark/score.py /tmp/humon-with-controls.csv \
  --generations benchmark/generations --controls /tmp/humon-human.json --offline
```

Compare the reconstructed text hashes with the frozen manifest before comparing scores. The manifest records extraction rules, source locations, and applicable source terms. [Distribution notes](distribution.md)

## Optional fresh local generation

The research replay scripts use a loopback llama.cpp server. The reference run used [build b12823](https://github.com/ggml-org/llama.cpp/releases/tag/b12823) with [Qwen3-4B-Instruct-2507 Q4_K_M](https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-GGUF/tree/a06e946bb6b655725eafa393f4a9745d460374c9) and greedy decoding. A fresh run is an additional experiment. Use the archived passages to reproduce the published tables.

```sh
llama-server --model /path/to/Qwen3-4B-Instruct-2507-Q4_K_M.gguf \
  --alias Qwen3-4B-Instruct-2507-Q4_K_M --host 127.0.0.1 --port 43861 \
  --ctx-size 4096 --parallel 1 --n-gpu-layers 0
```

From another terminal, run `python benchmark/run_local.py --results /tmp/humon-local-replay`. The same output directory can be used with `benchmark/repair_local.py` and `benchmark/anchor_local.py`. See the [checkpoints](../benchmark/checkpoints.md) for the sequence and [baseline hashes](../benchmark/baselines.json) for source versions. The [Humanizer comparator](https://github.com/blader/humanizer/tree/a32f24407364c74c812b43c15926d638bee1e072) is referenced at its evaluated commit.
