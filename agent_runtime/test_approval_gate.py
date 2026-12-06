import unittest

from agent_runtime.approval_gate import decide, filter_actions


class ApprovalGateTests(unittest.TestCase):
    def test_read_only_work_is_allowed(self):
        self.assertTrue(decide("research").allowed)
        self.assertTrue(decide("draft").allowed)

    def test_external_actions_are_blocked_without_approval(self):
        result = decide("publish")
        self.assertFalse(result.allowed)
        self.assertTrue(result.requires_approval)

    def test_approval_is_specific_to_one_action(self):
        self.assertTrue(decide("publish", approved_action="publish").allowed)
        self.assertFalse(decide("purchase", approved_action="publish").allowed)

    def test_unknown_action_fails_closed(self):
        self.assertFalse(decide("do_something_new").allowed)

    def test_plan_filter(self):
        allowed, blocked = filter_actions(["research", "draft", "publish", "purchase"])
        self.assertEqual(allowed, ["research", "draft"])
        self.assertEqual(blocked, ["publish", "purchase"])


if __name__ == "__main__":
    unittest.main()
