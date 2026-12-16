# Accessibility

## Scope and goals

This research project delivers Python and Rust libraries and command-line
examples, Markdown documentation, and generated figures. It has no web
application interface. Our goal is to make instructions, results and research
figures available as readable text and to work toward WCAG 2.2 AA for the
rendered documentation. No whole-product WCAG conformance claim is made.

## Supported surfaces and environments

The Python `ndr-game` interface provides text help and JSON results. The
`sweep` command also writes UTF-8 CSV files with labelled columns and units
beside all three figures; its JSON output identifies both image and data paths.
The [scenario-sweep documentation](docs/research/scenario-sweeps-and-game-equilibria.md)
provides short descriptions, visible explanations of trends and values, and
links to the full data. Plot series have distinct line patterns as well as
colour.

The automated figure checks use the pinned Python development environment on
Linux with Matplotlib's non-interactive Agg renderer. Markdown and CSV can be
read as source text independently of the GitHub renderer. This does not
establish compatibility with every terminal, browser, spreadsheet or screen
reader.

## Known limitations and assessment status

Automated checks verify that the exported values match every plotted point,
that the committed CSV files remain reproducible, and that series use distinct
line patterns. They do not evaluate a complete assistive-technology journey.
Screen-reader use, keyboard navigation of rendered documentation, zoom and
reflow, and all documentation contrast combinations remain unassessed.

The PNGs contain rasterised labels and no embedded text alternative. Distribute
them with their adjacent descriptions and CSV files. Mathematical notation,
Mermaid diagrams and Markdown tables depend on the selected renderer; consult
the surrounding prose or source text if these are not announced clearly.
Rust command-line examples have not received a separate accessibility
evaluation. The figures are synthetic research illustrations, with the same
scientific and decision-use limitations as the rest of this repository.

## Reporting a barrier

Use the repository's [bug-report form](https://github.com/edithatogo/new-drug-reimbursement-game/issues/new?template=bug_report.md)
and include the affected page or command, software and assistive-technology
versions, expected behaviour, and a minimal synthetic example. Do not include
patient information, confidential reimbursement data or credentials. Report
security concerns through [SECURITY.md](SECURITY.md). The maintainer reviews
reports; no response time is guaranteed.

## Contribution and verification

Keep labels and units in text, use descriptive links, and provide text/data
alternatives for new informative figures. Use a visible cue in addition to
colour for different series. Run the existing quality gate and the focused
figure checks in the pinned development environment:

```sh
python scripts/run_quality_gate.py
python -m unittest discover -s tests -p test_scenario_sweeps.py -v
```

Inspect regenerated figures and the rendered descriptions before publishing.
Record the actual revision, platform, assistive technology, journey and result
when conducting manual evaluation. A test pass or the presence of this page is
not a substitute for those observations. Reference guidance is available from
[W3C on complex images](https://www.w3.org/WAI/tutorials/images/complex/) and
[WCAG 2.2 Use of Color](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html).

## Ownership and maintenance

The repository maintainer owns accessibility follow-up. Keep this page, figure
descriptions and data alternatives current when their underlying outputs
change, and include remaining barriers in the same pull request and Conductor
maintenance record. The shared [account accessibility guidance](https://github.com/edithatogo/.github/blob/main/ACCESSIBILITY.md)
provides additional contribution and reporting context.
