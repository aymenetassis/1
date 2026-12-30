import time
import unittest

from simulation import ProducerConsumerSimulation


class SimulationTests(unittest.TestCase):
    def setUp(self):
        self.sim = ProducerConsumerSimulation(producers=1, capacity=2, consumers=1,
                                               producer_speed=0.3, consumer_speed=0.3)

    def tearDown(self):
        self.sim.stop()

    def wait_until(self, predicate, timeout=2.0):
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            if predicate():
                return True
            time.sleep(0.03)
        return predicate()

    def test_producer_and_consumer_keep_buffer_within_capacity(self):
        self.sim.start()
        self.assertTrue(self.wait_until(lambda: self.sim.snapshot()["produced"] > 0))
        for _ in range(8):
            state = self.sim.snapshot()
            self.assertGreaterEqual(state["occupancy"], 0)
            self.assertLessEqual(state["occupancy"], state["capacity"])
            time.sleep(0.03)

    def test_workers_continue_after_a_consume_releases_a_slot(self):
        self.sim = ProducerConsumerSimulation(producers=2, capacity=2, consumers=1,
                                               producer_speed=0.3, consumer_speed=0.3)
        self.sim.start()
        self.assertTrue(self.wait_until(lambda: self.sim.snapshot()["consumed"] > 0, timeout=2.0))
        consumed = self.sim.snapshot()["consumed"]
        self.assertTrue(self.wait_until(lambda: self.sim.snapshot()["produced"] > consumed,
                                        timeout=1.0))

    def test_pause_resume_and_reset(self):
        self.sim.start()
        self.assertTrue(self.wait_until(lambda: self.sim.snapshot()["produced"] > 0))
        self.sim.pause()
        paused = self.sim.snapshot()
        self.assertEqual(paused["status"], "paused")
        produced = paused["produced"]
        time.sleep(0.45)
        self.assertEqual(self.sim.snapshot()["produced"], produced)
        self.sim.start()
        self.assertEqual(self.sim.snapshot()["status"], "running")
        self.sim.reset()
        state = self.sim.snapshot()
        self.assertEqual(state["status"], "stopped")
        self.assertEqual(state["occupancy"], 0)
        self.assertEqual(state["produced"], 0)
        self.assertEqual(state["consumed"], 0)

    def test_full_and_empty_semaphore_counts_match_snapshot(self):
        state = self.sim.snapshot()
        self.assertEqual(state["semaphores"]["empty"], state["capacity"] - state["occupancy"])
        self.assertEqual(state["semaphores"]["full"], state["occupancy"])
        self.assertEqual(state["semaphores"]["mutex"], 1)

    def test_step_advances_one_operation(self):
        before = self.sim.snapshot()
        self.sim.step_forward()
        self.assertTrue(self.wait_until(lambda: self.sim.snapshot()["status"] == "paused"))
        after = self.sim.snapshot()
        self.assertEqual(after["produced"] + after["consumed"],
                         before["produced"] + before["consumed"] + 1)


if __name__ == "__main__":
    unittest.main()
