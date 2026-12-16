import csv
import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from matplotlib.axes import Axes

from reimbursement_game.cli import main
from reimbursement_game.sweeps import generate_all_figures


class ScenarioSweepsTests(unittest.TestCase):
    def test_csv_alternatives_match_every_plotted_value_and_distinct_line_styles(self) -> None:
        plotted_lines = []
        original_plot = Axes.plot

        def record_plot(axes, *args, **kwargs):
            lines = original_plot(axes, *args, **kwargs)
            plotted_lines.extend(lines)
            return lines

        headings = (
            ("incremental_cost_gbp", "scenario_1_nebh_qaly", "scenario_2_nebh_qaly",
             "scenario_3_nebh_qaly", "scenario_4_nebh_qaly"),
            ("manufacturer_bargaining_share", "manufacturer_rent_gbp",
             "institution_net_benefit_gbp_equivalent"),
            ("rebate_rate", "monitoring_passed_net_price_gbp",
             "monitoring_failed_net_price_gbp"),
        )
        with tempfile.TemporaryDirectory() as temp_dir:
            with patch.object(Axes, "plot", record_plot):
                paths = generate_all_figures(Path(temp_dir))
            offset = 0
            for path, fields, row_count in zip(paths, headings, (200, 101, 50), strict=True):
                with self.subTest(figure=path.name):
                    committed_data = Path(__file__).resolve().parents[1] / "docs/figures" / path.with_suffix(".csv").name
                    self.assertEqual(path.with_suffix(".csv").read_bytes(), committed_data.read_bytes())
                    with path.with_suffix(".csv").open(encoding="utf-8", newline="") as source:
                        reader = csv.DictReader(source)
                        self.assertEqual(reader.fieldnames, list(fields))
                        rows = list(reader)
                    self.assertEqual(len(rows), row_count)
                    lines = plotted_lines[offset:offset + len(fields) - 1]
                    self.assertEqual(len({line.get_linestyle() for line in lines}), len(lines))
                    for field, line in zip(fields[1:], lines, strict=True):
                        self.assertEqual([float(row[fields[0]]) for row in rows], list(line.get_xdata()))
                        self.assertEqual([float(row[field]) for row in rows], list(line.get_ydata()))
                    offset += len(lines)
            self.assertEqual(offset, len(plotted_lines))

    def test_generate_all_figures_creates_non_empty_artifacts(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            out_dir = Path(temp_dir)
            paths = generate_all_figures(out_dir)
            self.assertEqual(len(paths), 3)
            for path in paths:
                self.assertTrue(path.is_file())
                self.assertGreater(path.stat().st_size, 1000)

    def test_cli_sweep_command_executes_successfully(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            output = io.StringIO()
            with redirect_stdout(output):
                status = main(["sweep", "--output-dir", temp_dir])
            self.assertEqual(status, 0)
            value = json.loads(output.getvalue())
            self.assertEqual(value["status"], "success")
            self.assertEqual(len(value["generated_figures"]), 3)
            self.assertEqual(
                value["generated_data"],
                [str(Path(path).with_suffix(".csv")) for path in value["generated_figures"]],
            )
            self.assertTrue(all(Path(path).is_file() for path in value["generated_data"]))


if __name__ == "__main__":
    unittest.main()
