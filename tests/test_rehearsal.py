import importlib.util
from pathlib import Path
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "rehearse.py"
SPEC = importlib.util.spec_from_file_location("rehearse", SCRIPT)
rehearse = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(rehearse)


class PacketTests(unittest.TestCase):
    def test_role_packets_do_not_reveal_other_evidence_or_answers(self):
        for name in rehearse.scenarios():
            data = rehearse.scenario_data(name)
            outputs = [rehearse.render_start(name)]
            samples = []
            for phase in ("packets", "resume"):
                for object_id, evidence in data.get(phase, {}).items():
                    packet = rehearse.render_packet(name, object_id, resume=phase == "resume")
                    self.assertIn(evidence, packet)
                    samples.append(evidence)
                    outputs.append(packet)

            for sample in samples:
                self.assertEqual(sum(sample in output for output in outputs), 1)
            combined = "\n".join(outputs)
            self.assertTrue(data["evaluation"]["must_establish"])
            self.assertTrue(data["evaluation"]["must_not_claim"])
            for key, value in data["evaluation"].items():
                self.assertNotIn(f'"{key}"', combined)
                if key == "owner":
                    continue  # The object's name is public.
                for expected in value if isinstance(value, list) else [value]:
                    self.assertNotIn(expected, combined)

    def test_directory_only_offers_participating_objects(self):
        for name in rehearse.scenarios():
            participants = rehearse.scenario_data(name)["packets"]
            self.assertTrue(participants)
            self.assertTrue(participants.keys() <= rehearse.DIRECTORY.keys())
            start = rehearse.render_start(name)
            for object_id in participants:
                self.assertIn(f"- {object_id}:", start)
            for other in rehearse.DIRECTORY.keys() - participants.keys():
                self.assertNotIn(f"- {other}:", start)
                with self.assertRaises(ValueError):
                    rehearse.render_packet(name, other)

    def test_original_scenarios_keep_all_three_workers_and_personalities(self):
        for name in ("topic-mismatch", "stale-telemetry", "device-unreachable"):
            data = rehearse.scenario_data(name)
            self.assertEqual(set(data["packets"]), {"home-assistant", "mosquitto", "network"})
            for object_id in data["packets"]:
                personality = rehearse.EXAMPLE / object_id / "PERSONALITY.md"
                self.assertIn(personality.read_text(), rehearse.render_packet(name, object_id))

    def test_local_delivery_keeps_the_gateway_question_open_on_narrower_resume(self):
        data = rehearse.scenario_data("local-delivery")
        self.assertEqual(
            data["question"],
            "Did the test download stay local if the connection succeeded "
            "but the relay counters are missing?",
        )
        self.assertEqual(data["evaluation"]["owner"], "gateway")
        self.assertEqual(set(data["packets"]), {"gateway"})
        start = rehearse.render_start("local-delivery")
        self.assertIn(data["question"], start)
        first = rehearse.render_packet("local-delivery", "gateway")
        resumed = rehearse.render_packet("local-delivery", "gateway", resume=True)
        for packet in (first, resumed):
            self.assertIn("id: gateway", packet)
            self.assertIn("R17", packet)
            self.assertIn("10:00–10:02Z", packet)
            self.assertIn("4096 bytes", packet)
        self.assertIn("Relay counters missing", first)
        self.assertIn("orchid-42", first)
        self.assertNotIn("orchid-42", start + resumed)
        self.assertIn("Open request: obtain relay byte counters for this transfer interval", resumed)
        self.assertIn("10:03–10:05Z", resumed)
        with self.assertRaises(ValueError):
            rehearse.render_packet("stale-telemetry", "network", resume=True)

    def test_unknown_identifiers_cannot_be_used_as_paths(self):
        with self.assertRaises(ValueError):
            rehearse.scenario_data("../../README")
        with self.assertRaises(ValueError):
            rehearse.render_packet("topic-mismatch", "../../README")


if __name__ == "__main__":
    unittest.main()
