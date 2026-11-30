import io
import unittest
from unittest.mock import patch

import main
from src.data_loader import DataError


def run_program(answers):
    """Run the whole program with scripted answers and return what it printed."""
    with patch("builtins.input", side_effect=answers):
        with patch("sys.stdout", new_callable=io.StringIO) as output:
            main.main()
    return output.getvalue()


class EndToEndTests(unittest.TestCase):
    def test_shows_modifications_and_totals(self):
        output = run_program(["3", "1", "2500", "n"])
        self.assertIn("Acceleration build: Volkswagen Golf GTI", output)
        self.assertIn("ECU tune", output)
        self.assertIn("$2,340.00", output)
        self.assertIn("$160.00", output)

    def test_shows_estimated_horsepower(self):
        output = run_program(["3", "1", "2500", "n"])
        self.assertIn("+50-70", output)
        self.assertIn("275-310 hp", output)

    def test_shows_unchanged_horsepower_for_a_braking_build(self):
        self.assertIn("210 hp (unchanged)", run_program(["3", "3", "2500", "n"]))

    def test_explains_when_nothing_fits_the_budget(self):
        output = run_program(["1", "1", "5", "n"])
        self.assertIn("No modification for this goal fits your budget", output)

    def test_plans_several_builds(self):
        output = run_program(["1", "1", "900", "y", "2", "2", "900", "n"])
        self.assertIn("Honda Civic Si (2017-2020)\n1.5L", output)
        self.assertIn("Subaru WRX (2015-2021)\n2.0L", output)

    def test_ctrl_c_exits_cleanly(self):
        self.assertIn("Goodbye!", run_program(KeyboardInterrupt))

    def test_output_fits_an_80_column_terminal(self):
        output = run_program(["1", "4", "20000", "n"])
        longest_line = max(len(line) for line in output.splitlines())
        self.assertLessEqual(longest_line, 80)

    def test_data_problem_exits_with_a_message(self):
        with patch("main.run", side_effect=DataError("file is missing")):
            with self.assertRaisesRegex(SystemExit, "file is missing"):
                main.main()


if __name__ == "__main__":
    unittest.main()
