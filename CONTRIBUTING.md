# Contributing

Reproduce a problem with the smallest relevant fixture. Good first contributions include testing Thai segmentation, improving character motion, adding original poses, and verifying installation on another platform.

1. Fork this repository and work on a branch. Keep the distributable skill self-contained in `plugin/skills/whatif-flat/`.
2. Use relative paths. Never commit credentials, chat logs, a local home directory, an episode archive or a voice recording. Keep original licensing notices and explain any assets you add.
3. From the repository root run the following checks.

```sh
python tools/package_skill.py
claude plugin validate --strict ./plugin
claude plugin validate --strict .
```

The packaging test uses Python 3.11+ and Node 20+. It validates a clean installation in a temporary directory, checks module imports without executing the film, and writes `dist/whatif-flat.zip`. Claude Code is needed only for its manifest checks. These steps use no paid services.

4. For visual changes describe the expected result and include a small owned example or a frame time where a reviewer can inspect it.
5. Open a pull request with your operating system, test results and scope. Flag any behavior that was not verified. Source contributions should be available under this repository's MIT terms.
