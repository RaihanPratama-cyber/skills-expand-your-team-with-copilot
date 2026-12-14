import unittest
from unittest.mock import patch

from src.backend.routers.activities import get_activities


class ActivityDifficultyTests(unittest.TestCase):
    @patch("src.backend.routers.activities.activities_collection.find")
    def test_selected_difficulty_filters_activities(self, find_activities):
        for difficulty in ("Beginner", "Intermediate", "Advanced"):
            with self.subTest(difficulty=difficulty):
                find_activities.reset_mock()

                get_activities(difficulty=difficulty)

                find_activities.assert_called_once_with(
                    {"difficulty": difficulty}
                )

    @patch("src.backend.routers.activities.activities_collection.find")
    def test_unfiltered_request_includes_every_difficulty_level(
        self, find_activities
    ):
        find_activities.return_value = [
            {"_id": "Beginner activity", "difficulty": "Beginner"},
            {"_id": "Intermediate activity", "difficulty": "Intermediate"},
            {"_id": "Advanced activity", "difficulty": "Advanced"},
            {"_id": "Unspecified activity"},
        ]

        activities = get_activities()

        find_activities.assert_called_once_with({})
        self.assertEqual(
            {activity.get("difficulty") for activity in activities.values()},
            {"Beginner", "Intermediate", "Advanced", None},
        )


if __name__ == "__main__":
    unittest.main()
