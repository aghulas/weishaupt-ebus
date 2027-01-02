"""Two public messages of a circuit must not have the same name (scripts/metadata.py, same_names)."""
import sys
import unittest

from test_scripts import SCRIPTS

sys.path.insert(0, SCRIPTS)
import metadata  # noqa: E402


def entry(name, **keys):
    return {"label": {"en": name, "fr": f"{name} (fr)"}, "e": keys}


class TestSameNames(unittest.TestCase):
    def test_the_second_message_of_a_name_is_reported_in_each_language(self):
        bad = metadata.same_names({"fs1/RoomTemp": entry("Room temperature"), "fs1/HpRoomTemp": entry("Room temperature")})
        self.assertEqual(bad, ["fs1/HpRoomTemp: has the en name of fs1/RoomTemp, 'Room temperature'",
                               "fs1/HpRoomTemp: has the fr name of fs1/RoomTemp, 'Room temperature (fr)'"])

    def test_another_circuit_a_hypothesis_and_an_alternate_path_may_have_it(self):
        self.assertEqual(metadata.same_names({
            "fs1/RoomTemp": entry("Room temperature"), "fs2/RoomTemp": entry("Room temperature"),
            "fs1/FbRoomTemp": entry("Room temperature", hypothesis="h001"),
            "fs1/RoomTempB": entry("Room temperature", alternate="RoomTemp")}), [])


if __name__ == "__main__":
    unittest.main()
