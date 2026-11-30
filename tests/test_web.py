import unittest
from unittest.mock import patch

import website
from src.data_loader import DataError
from src.web import create_app


class WebsiteTests(unittest.TestCase):
    def setUp(self):
        self.client = create_app().test_client()

    def get_page(self, **form):
        response = self.client.get("/", query_string=form)
        self.assertEqual(response.status_code, 200)
        return response.get_data(as_text=True)

    def test_home_page_shows_the_form(self):
        page = self.get_page()
        self.assertIn("Plan my build", page)
        self.assertNotIn("Total cost", page)

    def test_shows_the_same_plan_as_the_command_line(self):
        page = self.get_page(vehicle="gti-mk7", goal="acceleration", budget="$2,500")
        for text in ("ECU tune", "$2,340.00", "$160.00", "275-310 hp"):
            self.assertIn(text, page)

    def test_explains_when_nothing_fits_the_budget(self):
        page = self.get_page(vehicle="gti-mk7", goal="braking", budget="5")
        self.assertIn("No modification for this goal fits your budget", page)

    def test_invalid_forms_show_an_error_instead_of_crashing(self):
        valid = {"vehicle": "gti-mk7", "goal": "braking", "budget": "500"}
        for field, value, message in (
            ("vehicle", "spaceship", "Please choose a vehicle"),
            ("goal", "", "Please choose a performance goal"),
            ("budget", "", "Please enter a budget"),
            ("budget", "nan", "Please enter a budget above"),
        ):
            with self.subTest(field=field, value=value):
                self.assertIn(message, self.get_page(**{**valid, field: value}))

    def test_missing_fields_show_an_error(self):
        self.assertIn("Please choose a vehicle", self.get_page(budget="500"))

    def test_escapes_submitted_text(self):
        self.assertNotIn("<script>", self.get_page(budget="<script>"))

    def test_data_problem_exits_with_a_message(self):
        with patch("website.create_app", side_effect=DataError("file is missing")):
            with self.assertRaisesRegex(SystemExit, "file is missing"):
                website.main()


if __name__ == "__main__":
    unittest.main()
