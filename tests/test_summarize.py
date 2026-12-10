import io
import unittest
from tools.summarize import summarize

HEADER = 'app,scenario,success,seconds\n'


class MeasurementsTest(unittest.TestCase):
    def test_failures_count_without_skewing_latency(self):
        result = summarize(io.StringIO(HEADER + 'ezviz,idle,true,2\nezviz,idle,false,\nezviz,idle,true,4\n'))[0]
        self.assertEqual(result['trials'], 3)
        self.assertEqual(result['success_rate'], 2 / 3)
        self.assertEqual(result['median_seconds'], 3)
        self.assertEqual(result['p95_seconds'], 4)

    def test_all_failures_have_no_latency(self):
        result = summarize(io.StringIO(HEADER + 'home_assistant,idle,false,\n'))[0]
        self.assertIsNone(result['median_seconds'])
        self.assertIsNone(result['p95_seconds'])

    def test_scenarios_and_apps_are_separate(self):
        data = 'ezviz,idle,true,9\nezviz,awake,true,1\nhome_assistant,idle,true,5\n'
        self.assertEqual(len(summarize(io.StringIO(HEADER + data))), 3)

    def test_invalid_durations_rejected(self):
        for value in ('nan', 'inf', '-1', '', 'word'):
            with self.subTest(value=value), self.assertRaises(ValueError):
                summarize(io.StringIO(HEADER + f'ezviz,idle,true,{value}\n'))

    def test_invalid_rows_rejected(self):
        for row in ('ezviz,idle,false,5', 'ezviz,idle,maybe,', 'ezviz,idle,true,1,extra', 'ezviz,idle,true'):
            with self.subTest(row=row), self.assertRaises(ValueError):
                summarize(io.StringIO(HEADER + row + '\n'))

    def test_empty_input_rejected(self):
        with self.assertRaises(ValueError):
            summarize(io.StringIO(HEADER))


if __name__ == '__main__':
    unittest.main()
