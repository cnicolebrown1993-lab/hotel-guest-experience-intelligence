"""Run the hotel pipeline against a tiny, synthetic dataset."""
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import pandas as pd


class HotelPipelineTest(unittest.TestCase):
    def test_pipeline_end_to_end(self):
        source = Path(__file__).resolve().parents[1] / "src" / "clean_hotel_reviews.py"

        with tempfile.TemporaryDirectory() as temp_dir:
            project = Path(temp_dir)
            (project / "src").mkdir()
            (project / "data" / "raw").mkdir(parents=True)
            script = project / "src" / source.name
            shutil.copy2(source, script)

            base = {
                "Hotel_Address": "1 Example Street London United Kingdom",
                "Additional_Number_of_Scoring": 0,
                "Review_Date": "8/4/2015",
                "Average_Score": 8.0,
                "Hotel_Name": "Example Hotel",
                "Reviewer_Nationality": "United Kingdom",
                "Negative_Review": "Dirty bathroom",
                "Review_Total_Negative_Word_Counts": 2,
                "Total_Number_of_Reviews": 3,
                "Positive_Review": "Friendly staff",
                "Review_Total_Positive_Word_Counts": 2,
                "Total_Number_of_Reviews_Reviewer_Has_Given": 1,
                "Reviewer_Score": 6.0,
                "Tags": "[' Business trip ', ' Solo traveler ', ' Standard Room ', ' Stayed 2 nights ']",
                "days_since_review": "1 days",
                "lat": 51.5,
                "lng": -0.1,
            }
            good = dict(base, Review_Date="8/5/2015", Reviewer_Score=9.2,
                        Negative_Review="No Negative", Positive_Review="Clean room")
            boundary = dict(base, Hotel_Address="2 Example Street Paris France",
                            Review_Date="8/6/2015", Reviewer_Score=7.0,
                            Negative_Review="Nothing", Positive_Review="No Positive",
                            Tags="invalid", lat=None, lng=None)
            unclassified = dict(base, Review_Date="8/7/2015", Reviewer_Score=5.0,
                                Negative_Review="Disappointing overall", Positive_Review="No Positive")
            pd.DataFrame([base, base.copy(), good, boundary, unclassified]).to_csv(
                project / "data" / "raw" / "Hotel_Reviews.csv", index=False
            )

            run = subprocess.run([sys.executable, str(script)], cwd=project,
                                 capture_output=True, text=True, timeout=120)
            self.assertEqual(run.returncode, 0, run.stdout + "\n" + run.stderr)
            self.assertIn("Export validation: PASSED", run.stdout)

            output = project / "data" / "processed"
            result = pd.read_csv(output / "hotel_reviews_cleaned.csv")
            self.assertEqual(len(result), 4)
            self.assertEqual(result["Hotel_ID"].nunique(), 2)
            self.assertEqual(result["Low_Rating_Flag"].sum(), 2)
            self.assertAlmostEqual(result["Reviewer_Score"].mean(), 6.8)

            low = result.loc[result["Reviewer_Score"] == 6.0].iloc[0]
            self.assertEqual(low["Negative_Cleanliness"], 1)
            self.assertEqual(low["Negative_Bathroom"], 1)
            self.assertEqual(low["Positive_Staff_Service"], 1)
            self.assertEqual(low["Trip_Purpose"], "Business")
            self.assertEqual(low["Stay_Nights"], 2)

            high = result.loc[result["Reviewer_Score"] == 9.2].iloc[0]
            self.assertEqual(high["Has_Negative_Feedback"], 0)
            self.assertEqual(high["Negative_Theme_Count"], 0)

            edge = result.loc[result["Reviewer_Score"] == 7.0].iloc[0]
            self.assertEqual(edge["Low_Rating_Flag"], 0)
            self.assertEqual(edge["Has_Negative_Feedback"], 0)
            self.assertEqual(edge["Missing_Coordinates_Flag"], 1)
            self.assertEqual(edge["Tags_Parse_Failed"], 1)
            self.assertEqual(edge["Hotel_Country"], "France")

            unknown = result.loc[result["Reviewer_Score"] == 5.0].iloc[0]
            self.assertEqual(unknown["Unclassified_Negative_Feedback"], 1)

            summary = pd.read_csv(output / "theme_analysis_summary.csv")
            self.assertEqual(summary.loc[summary["Theme"] == "Cleanliness",
                                         "Reviews_With_Theme"].iloc[0], 1)
            self.assertTrue((output / "classification_quality_review_v2.csv").exists())


if __name__ == "__main__":
    unittest.main()
