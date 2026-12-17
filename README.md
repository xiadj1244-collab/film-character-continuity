# Film Character Continuity · 0.1.0
[简体中文](README.zh-CN.md) · [Manual evaluation](tests/visual.md)

A Chinese-first, model-independent Agent Skill for fictional screen continuity. Give each reference a limited job, compile independent shot briefs and repair only failed shots. No hosted service, biometric matching, image processor or model credentials. The optional offline compiler produces Chinese text; the agent can work in your language.

Copy only [the skill folder](skills/film-character-continuity) into your project's .agents/skills/ and open the project in a compatible agent. [Skill conventions](https://learn.chatgpt.com/docs/build-skills). Alternatively provide the SKILL.md and references directly.

> Use $film-character-continuity. A is the approved face and hair, B the build, C the jacket only. Write separate front and rear full-length prompts. Do not generate images.

Try from this repository root with Python 3.9+ (standard library):

    python3 skills/film-character-continuity/scripts/brief.py examples/ferry.json
    python3 -B -m unittest discover -s tests -v

Compare [expected output](examples/briefs.txt). The program rejects conflicting source assignments, not contradictory prose or visual errors. Use authorized references only; examples contain fictional text, no images. Keep private shots outside the repository. No visual performance claims.

## License

Project code and documentation are available under the [MIT License](LICENSE). Upstream materials retain their own licenses.
