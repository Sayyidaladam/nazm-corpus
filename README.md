# nazm-corpus

A multilayer-annotated Qur'an corpus in Indonesian.

## What this lab builds

1. **Multilayer-annotated Qur'an corpus** — every word and verse annotated in Indonesian: root, morphology, i'rab, meaning, theme, Makki-Madani, asbab nuzul, qiraat. Searchable by root, theme, or sentence pattern.
2. **Tafsir comparison engine** — one verse across many tafsir, classical to contemporary, Indonesian to Middle Eastern, showing agreement, difference, and change over centuries. Systematically for Hamka, Quraish Shihab, and Kemenag.
3. **Qur'an knowledge graph** — prophets, peoples, places, laws, concepts, akhlak, and their relations.
4. **Qiraat and mushaf corpus** — Hafs, Warsh and others side by side, rasm Uthmani vs imla'i, toward digital manuscript collation.
5. **Citation-based tafsir assistant** — every answer cites verse and tafsir source, shows a certainty level, and refuses when no source exists.

## Validation standard

Every word and claim is labelled **TERVALIDASI** (validated) or **DRAF** (draft). AI output stays DRAF until a human validates it. AI assists, it does not replace the mufassir.

## Sources

- Arabic text: Tanzil Project, *Tanzil Quran Text (Uthmani, Version 1.1)*, CC BY 3.0.
- Indonesian translation: Bimas Islam Kemenag, *Al-Qur'an dan Terjemahannya: Edisi Penyempurnaan 2019*.
- English translation: Saheeh International.
- Morphology: Quranic Arabic Corpus (Leeds).
- Tafsir: Hamka (*Tafsir Al-Azhar*), Quraish Shihab (*Tafsir Al-Mishbah*), Kemenag (*Al-Qur'an dan Tafsirnya*). Summaries are paraphrases, not long quotations; page numbers unverified from print editions stay DRAF.

## Status

- Prototype *Prototipe Korpus Al-Fatihah* and *Prototipe Korpus Al-Baqarah* (QS 2:1-30, 450 tokens) in progress.
- Standards locked in `standar-korpus.md`.
- Full Qur'an draft target: months 2-3 of the fast schedule; human validation months 4-6.

## License note

Summaries and short attributed quotations only. Hamka is protected until 2051; Al-Mishbah is protected; Kemenag texts need a copyright-page check; Saheeh International is non-commercial.

## Catatan bacaan & riset UCR

- [Catatan bacaan UCR — klaster Qur'an](dossiers/catatan-bacaan-ucr-quran.md) — Klar (ed.), El-Awa, Mir; relevansinya ke nazm-corpus dan geometryqu.
- [Bibliografi UCR — klaster Qur'an](dossiers/bibliografi-ucr-quran.bib) — BibTeX 3 entri.
- [Skema field 'amud (tema poros) per surah](dossiers/amud-tema-poros.md) — gelombang pertama 6 surah berstatus draf.

## License

This repository is dual-licensed — see [LICENSE](LICENSE) for the full texts:

- **Code** (the project's software and tooling) — MIT License.
- **Original content & data** (annotation layers, summaries, dossiers,
  standards, and documentation written for this project) — CC BY 4.0,
  with attribution to Ahmad Sayyid Al Adam and a link to this repository.

Third-party texts are **not** covered by these licenses; they remain under
their own terms as set out in the License note above.
