# Security Policy

## Supported Versions

| Version | Supported |
|---|---|
| `main` | Yes |

AquaSOT is a research prototype, not hardened for production use.

## Reporting a Vulnerability

Please do not report security problems in public issues, discussions, or pull
requests.

Report them privately: [Report a vulnerability](https://github.com/luhanghong/AquaSOT/security/advisories/new)
(the **Security** tab, then **Report a vulnerability**).

Include what you can of:

- the affected component and version (or commit);
- steps to reproduce, with the environment used;
- the impact, and a suggested fix if you have one.

## What to Expect

- An acknowledgement within 7 days.
- Updates as the report is triaged and fixed, through the private report.
- Coordinated disclosure once a fix is released, with credit to you unless you
  prefer otherwise.

## Scope

In scope: the code in this repository (model, training, evaluation, and
preprocessing scripts).

Out of scope: third-party dependencies such as PyTorch, timm, and OpenCV, the
RGBS50 dataset, and the MAE pretrained weights; report those upstream.
Checkpoints (`.pth`) are pickle files that can run code when loaded: load only
checkpoints from a source you trust.
