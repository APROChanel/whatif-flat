# What-If Flat for Claude

Turn a “what if?” premise into an editable vertical short. Claude gets a working animation kit with articulated characters, Thai and English captions, floating name tags, illustrated environments, a timing system and optional export tools.

**[Download the Claude skill ZIP](https://github.com/APROChanel/whatif-flat/releases/latest/download/whatif-flat.zip)** · [Read the skill](plugin/skills/whatif-flat/SKILL.md) · [Explore the character rig](plugin/skills/whatif-flat/demo/detail/rig_cast3.js) · [Technical guide](plugin/skills/whatif-flat/DEMO.md)

This is the public edition of APROChanel's **What-If Flat** workflow for [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar). It includes an original 20-second sample project, a Blender village set with its rendered plate, and the source for the reusable tools. The public distribution omits private production files, voice recordings and story-specific assets. The skill works independently of the HyperFrames rework.

## 1. Install in Claude

Choose **one** installation method for each environment.

### Claude on the web or desktop

1. Download **[whatif-flat.zip](https://github.com/APROChanel/whatif-flat/releases/latest/download/whatif-flat.zip)** from Releases. Keep the ZIP intact. GitHub's green **Code → Download ZIP** gives you the whole repository, which has a different layout.
2. Open Claude's settings and enable code execution and file creation. In some versions this is called **Create and edit files**. On a managed account your administrator may need to enable skills.
3. Open [Plugins](https://claude.ai/plugins), choose **Add → Upload plugin**, then select **whatif-flat.zip**. If your sidebar has **Customize**, go to **Customize → Skills → + → Create skill → Upload a skill**.
4. Enable **whatif-flat** and open a new chat. Paste the verification request below.

See [Anthropic's guide to skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude) for changes to the upload controls.

### Claude Code

In a terminal with Claude Code installed, run these commands.

```sh
claude plugin marketplace add APROChanel/whatif-flat
claude plugin install whatif@aprochanel
claude plugin list
```

Restart Claude Code and use **`/whatif:whatif-flat`**. The prefix is the plugin name. The skill carries its own assets, so you can keep your existing Lemo-Opuscar styles intact. For a manual personal install instead, extract the release ZIP into `~/.claude/skills/` so that `~/.claude/skills/whatif-flat/SKILL.md` exists. The manual command is `/whatif-flat`. Keep any existing installation backed up and avoid duplicate installs.

## 2. Verify the installation

Send this message to Claude. It should inspect the package without generating a movie.

> Use What-If Flat in setup-check mode. Locate STYLE.md, the v3 rig, the Kanit fonts and the village plate. Run the included doctor if available. Tell me what is installed, what is optional and what you could not test. Do not create or render a film.

The kit should report the character rig, both font subsets, a village background and nine checks. Missing Blender or Lemo tools only affect the corresponding local production steps. If Claude cannot find the skill, check the ZIP folder layout, the enable switch, and the chat or terminal session you opened after installing.

## 3. Use it

Give Claude a premise in ordinary language. State any requirements you care about and let it choose the rest.

> Use What-If Flat. What if everyone had a visible luck score? Make a 30-second vertical comedy with original characters. Use Thai captions with short English translations, floating scores, and a twist. Handle the script, staging, animation, sound cues and checks. Return editable files and an MP4 if the runtime supports it.

For an outline only, say “Plan only.” To continue a series, supply the previous continuity notes. To change a shot, identify its time range and describe the change you want.

| Goal | What you need |
| --- | --- |
| Use the skill in Claude | A Claude environment with custom skills enabled |
| Check the kit or preview the bundled scenes locally | Python 3.11+ and a modern browser |
| Check source syntax | Node.js 20+ |
| Export locally with sound | [Lemo-Opuscar](https://github.com/lemomo-ai/lemo-opuscar), its core dependencies, Git Bash or a POSIX shell, Node 20+, FFmpeg 7+ with ffprobe, and Python 3.11+ |
| Build new Blender background plates | Blender 5.x. The example PNG and projected marks are already included |

The skill provides instructions and editable source. Hosted Claude sessions vary in available tools, network access and execution limits. The ZIP does not install a renderer on your computer. A local Claude Code environment with the [export tools](plugin/skills/whatif-flat/DEMO.md#optional-mp4-toolchain) is the most reproducible path to MP4. The included instrumental examples require no paid voice service.

## 4. Inspect the code locally

```sh
git clone https://github.com/APROChanel/whatif-flat.git
cd whatif-flat/plugin/skills/whatif-flat
python scripts/whatif.py doctor
python scripts/whatif.py check demo
```

For an optional silent preview, run `python -m http.server 8080 --bind 127.0.0.1 --directory demo` and visit [localhost](http://127.0.0.1:8080/preview.html). Pause or scrub through the timeline. Choose the village, character acting, or expressions from the scene selector. Press Ctrl+C in your terminal to stop the server.

| Source | What to explore |
| --- | --- |
| [STYLE.md](plugin/skills/whatif-flat/STYLE.md) | Story structure, shot composition, captions, status changes and continuity |
| [Acting](plugin/skills/whatif-flat/demo/detail/acting.js) | Pose keyframes, gesture timing and expressions |
| [Village](plugin/skills/whatif-flat/demo/detail/village.js) | Draw a 2D actor at a point projected from the Blender camera |
| [Engine](plugin/skills/whatif-flat/demo/detail/engine.js) | Subtitles, name pins, colors, drawing and text bounds |
| [Animation checks](plugin/skills/whatif-flat/checks/README.md) | Required page data and verification limits |
| [Demo soundtrack](plugin/skills/whatif-flat/demo/mix.py) | Procedural score and event-driven foley |

## Updating

Download the new skill ZIP from [Releases](https://github.com/APROChanel/whatif-flat/releases) for a manual upload. For the Claude Code plugin, run `claude plugin marketplace update aprochanel` followed by `claude plugin update whatif@aprochanel`, then restart.

## Contributing and licenses

See [CONTRIBUTING.md](CONTRIBUTING.md) for a local test and packaging workflow. Original code and English guides use [MIT](LICENSE). The bundled math library retains its own MIT notice. The Kanit font files retain their SIL Open Font License. See [credits and scope](plugin/skills/whatif-flat/NOTICE.md).
