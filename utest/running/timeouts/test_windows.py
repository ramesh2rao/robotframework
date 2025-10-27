import unittest
import time
from threading import Thread

from robot.running.timeouts.windows import WindowsRunner
from robot.errors import TimeoutExceeded


class TestWindowsRunner(unittest.TestCase):

    def test_timeout_exceeded(self):
        def runnable():
            time.sleep(0.2)

        runner = WindowsRunner(0.1, TimeoutExceeded)
        with self.assertRaises(TimeoutExceeded):
            runner.run(runnable)

    def test_no_timeout(self):
        def runnable():
            time.sleep(0.1)
            return "success"

        runner = WindowsRunner(0.2, TimeoutExceeded)
        result = runner.run(runnable)
        self.assertEqual(result, "success")

    def test_pause_resume(self):
        results = []

        def runnable():
            time.sleep(0.2)
            results.append("a")
            runner.pause()
            time.sleep(0.2)
            results.append("b")
            runner.resume()
            time.sleep(0.2)
            results.append("c")

        runner = WindowsRunner(0.7, TimeoutExceeded)
        runner.run(runnable)
        self.assertEqual(["a", "b", "c"], results)


if __name__ == '__main__':
    unittest.main()
