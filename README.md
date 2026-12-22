# Skills

A collection of reusable agent skills. Each skill lives in its own subfolder and includes a `SKILL.md` with the full instructions, plus any reference files it depends on.

## Available skills

| Skill | Description |
| :--- | :--- |
| [escrita-pt-pt](escrita-pt-pt/) | Writes, reviews, and translates texts in European Portuguese (pt-PT) according to the 1990 Orthographic Agreement (AO90). Enforces European Portuguese vocabulary, grammar, and style, rejecting Brazilianisms, anglicisms, and unnecessary foreign terms. |
| [compras-portugal](compras-portugal/) | Finds the best prices for products sold to Portugal across European Amazon stores shipping there (including amazon.es with Prime), Portuguese shops (Fnac.pt, El Corte Inglês, Worten, Mauser), local Lisbon shops, dealdar.pt and the brand's official site. Returns a comparative table and a recommendation. |

## Repository structure

```text
.
├── LICENSE
├── README.md
└── <skill-name>/
    ├── SKILL.md          # Skill definition and instructions
    ├── README.md         # Brief overview of what the skill does
    └── references/       # Supporting reference files (optional)
```

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.
