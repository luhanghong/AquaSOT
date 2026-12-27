# Agent Instructions

Shared instructions for every AI agent tool working in this repository. This
file is the single source of instructions; edit it, never an adapter file.

## Project

AquaSOT is an end-to-end dual-modal single object tracking framework for
underwater environments. It fuses RGB camera and Forward-Looking Sonar (FLS)
data using a dual-stream Vision Transformer architecture with Deformable
Cross-Modal Attention (DCMA).

### Architecture

Dual-stream pipeline:

```
RGB [B, 3, H, W] -----> ViT-Base (RGB) ----+
                                           |---> DCMA Fusion ---> Modality-Specific Heads
Sonar [B, 1, H, W] ---> ViT-Base (Sonar) --+
```

Key components:

- **Backbones**: `lib/models/aquasot/vit.py` - Dual ViT-Base encoders (RGB: 3-ch, Sonar: 1-ch)
- **Fusion**: `lib/models/aquasot/fusion.py` - DCMA cross-modal attention (2-layer bidirectional)
- **Heads**: `lib/models/layers/head.py` - Separate CenterPredictor heads per modality
- **Model**: `lib/models/aquasot/aquasot.py` - Main dual-stream model (~200 lines)

Critical design decisions:

1. **Separate prediction heads**: Prevents prediction drift due to asymmetric FOV (FLS 120-160 deg vs RGB 60-70 deg)
2. **Asymmetric fusion weights**: Training uses 1.0 (full fusion) to fully train DCMA projections; Inference uses 0.3 (weak fusion) to preserve modality-specific information. BN adaptation recommended for ablation studies.
3. **Template update**: MixFormer three-tier strategy (confidence-aware)
4. **Target loss detection**: Dual-modal independent state machine (STABLE/UNCERTAIN/LOST)

### Configuration system

- **Base config**: `lib/config/aquasot/config.py` - All default parameters
- **YAML overrides**: `experiments/aquasot/*.yaml` - Only override existing keys (validation enforced)
- YAML cannot add new parameters, only modify existing ones from config.py

### Dataset structure

12 RGB-Sonar sequences (UUV1-12):

- Training: UUV1,2,4,5,6,7,8,9,10,11,12 (10,940 frames)
- Test/Validation: UUV3 (751 frames)

Default test set is configured in `cfg.DATA.TEST.SEQUENCES`.

Bounding box formats:

- Dataset/Evaluation: `(x, y, w, h)` top-left + size
- Model internal: `(cx, cy, w, h)` center + size

### Entry points

| Task | Entry Point |
|------|-------------|
| Training | `tracking/train.py` |
| Evaluation | `tracking/test.py` |
| Model export | `scripts/export_checkpoint.py` |
| Sonar preprocessing | `scripts/preprocess_sonar.py` |
| Fetch data and outputs | `scripts/fetch_artifacts.py` |

### Code conventions

- Follows OSTrack design philosophy (compact, direct feature extraction)
- Loss functions: GIoU (weight 2.0), L1 (weight 5.0), Focal (weight 1.0)
- Visibility filtering: GOT-10k style (excludes absent frames with GT=[0,0,0,0])
- Pretrained weights: `models/pretrained/`
- Training outputs: `outputs/`

## Commands

Installation (`environment.yml` creates the `aquasot_env_py38` conda env and
installs `requirements.txt`, which pulls the `+cu118` PyTorch builds from the
PyTorch index):

```bash
conda env create -f environment.yml
conda activate aquasot_env_py38
pip install -e .
```

Training:

```bash
# Standard dual-modal training
python tracking/train.py --script aquasot --config vitb_256_dual_auto

# With W&B logging
python tracking/train.py --script aquasot --config vitb_256_dual_auto --wandb
```

Evaluation:

```bash
# Dual-modal evaluation
python tracking/test.py --tracker aquasot --checkpoint outputs/train/checkpoints/model.pth

# Ablation studies (inference-time, requires --bn_adapt)
python tracking/test.py --checkpoint outputs/train/checkpoints/model.pth --eval_mode rgb_only --bn_adapt
python tracking/test.py --checkpoint outputs/train/checkpoints/model.pth --eval_mode sonar_only --bn_adapt
python tracking/test.py --checkpoint outputs/train/checkpoints/model.pth --eval_mode no_fusion --bn_adapt
```

Testing:

```bash
pytest tests/ -v                    # Run all tests
pytest tests/test_model_ostrack_style.py -v  # Run single test file
```

Data preprocessing:

```bash
python scripts/preprocess_sonar.py --all  # Convert sonar polar to Cartesian
```

Hugging Face artifacts (pinned in `scripts/hf_artifacts.yaml`):

```bash
python scripts/fetch_artifacts.py                # Fetch and verify data/ and outputs/
python scripts/fetch_artifacts.py --verify_only  # Verify local copies only
```

## Conventions

- GitHub flow with one maintainer: every change, the maintainer's own
  included, reaches `main` through a pull request merged with a merge commit
  (no squash, no rebase). No approval is required, because nobody can approve
  their own pull request, so the maintainer merges their own. Never push to
  `main` directly.
- Branches start from `main`, are deleted after the merge, and follow
  [Conventional Branch](https://conventionalbranch.org/) with three types:
  `feature/`, `bugfix/`, and `chore/` (docs, build, and maintenance). There is
  no `develop`, `release/`, or `hotfix/` branch: an urgent fix is a `bugfix/`,
  and a release is an annotated `vX.Y.Z` tag on `main`. A pushed release tag
  is never moved or deleted; a mistake is fixed by the next version.
- Commit messages and pull request titles follow
  [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/).
- `README.md` and `CONTRIBUTING.md` are canonical English; each
  translation (`docs/i18n/<NAME>.<locale>.md`) changes in the same change
  set. The front-page documents (README, CONTRIBUTING, CODE_OF_CONDUCT,
  SECURITY, LICENSE, and when needed TERMS, NOTICE, and COPYING), their
  translations, the header images in `.github/assets/`, and the settings
  record `.github/settings.yml` change together. README files may use emoji; README and CONTRIBUTING files and their
  translations may use non-English text.
- `.github/settings.yml` records the GitHub "About" panel (description,
  website, topics) and the template flag. GitHub does not read it: change
  the file first, then apply it on GitHub by hand; a change made on GitHub
  is copied back into the file.
- `.github/rulesets/*.json` records the GitHub rulesets: `main.json`
  (merge-commit pull requests only, no force-push, no deletion) and
  `release-tags.json` (`v*.*.*` tags cannot be moved or deleted). Neither has
  a bypass. GitHub does not read these files either: change the file first,
  then apply it on GitHub, and only when the user asks for it. A change made
  on GitHub is copied back into the file.
- When a change makes a doc inaccurate, fix the doc in the same change set.

## Layout

- `AGENTS.md` (this file): instructions. Tools that do not read it get a
  thin adapter that imports it, never a copy; `CLAUDE.md` holds only the
  `@AGENTS.md` import for Claude Code.
- `.agents/skills/<name>/SKILL.md`: project-specific skills, when the
  project has any (none yet). A tool that reads skills only from its own
  directory gets a relative link, `.<tool>/skills -> ../.agents/skills`.
