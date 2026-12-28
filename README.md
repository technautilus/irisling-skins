# Irisling skins

The public library of skins for Irisling, a living eye for iPhone and iPad. The app shows what lies in [`skins/`](skins), and everybody may send a skin.

| | Skin | Author | Licence |
| --- | --- | --- | --- |
| <img src="docs/compass-rose.png" width="96" alt="A pale compass rose in a violet iris"> | [Compass rose](skins/compass-rose.irisling) | Yunho Ding, with OpenAI Codex and Claude | MIT |

## Send a skin

1. Make a skin file with the [engine](https://github.com/yunho7687/irisling). Its format is described in [FORMAT.md](https://github.com/yunho7687/irisling/blob/main/main/apps/app_eyes/engine/pack/FORMAT.md).
2. Try it in the app: add it there from a file.
3. Put it into `skins/`, with a name like `my-skin.irisling`.
4. Check it: `python3 tools/library.py`
5. Open a pull request with a picture of the eye.

The checks run by themselves. Then a person looks at the skin and decides. After the merge it is in the app within minutes.

## What is taken

- Your own work, or work whose licence allows it. The file names the source in its credits.
- No eyes of characters from anime, films, games or brands, and nothing that is drawn after them, unless you hold the rights.
- Nothing hateful, sexual or made to shock.
- The file says its title, its author and one of these licences: `CC0-1.0`, `CC-BY-4.0`, `CC-BY-SA-4.0`, `MIT`.
- 2 MB at most.

Is something here yours, and should not be? [Open an issue](../../issues/new) and name the skin. It is taken out while the question is open.

## Licence

Each skin has the licence that its file names. The tools of this repository are under the [MIT licence](LICENSE).
