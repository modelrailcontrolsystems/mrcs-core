"""
Created on 10 Dec 2026

@author: Bruno Beloff (bbeloff@me.com)

python -m unittest -v unit/navigation/test_navigation.py

https://realpython.com/python-testing/
https://www.jetbrains.com/help/pycharm/creating-tests.html
"""

import unittest

from mrcs_core.data.json import JSONify
from mrcs_core.navigation.navigation import Direction, Heading, Orientation
from mrcs_core.test_support.mrcs_test_case import MRCSTestCase


# --------------------------------------------------------------------------------------------------------------------

class TestOrientation(MRCSTestCase):

    def test_keys(self):
        self.assertEqual(['UNKNOWN', 'FORWARDS', 'BACKWARDS'], list(Orientation.keys()))


    def test_items(self):
        self.assertEqual([Orientation.UNKNOWN, Orientation.FORWARDS, Orientation.BACKWARDS], Orientation.items())


    def test_values(self):
        self.assertEqual([0x00, 0x02, 0x03], [member.value for member in Orientation])


    def test_construct(self):
        self.assertEqual(Orientation.FORWARDS, Orientation(0x02))

        with self.assertRaises(ValueError):
            Orientation(0x01)


    def test_contains(self):
        self.assertTrue(0x03 in Orientation)
        self.assertFalse(0x01 in Orientation)
        self.assertFalse('FORWARDS' in Orientation)


    def test_is_known(self):
        self.assertFalse(Orientation.UNKNOWN.is_known())
        self.assertTrue(Orientation.FORWARDS.is_known())
        self.assertTrue(Orientation.BACKWARDS.is_known())


    def test_as_json(self):
        self.assertEqual('FORWARDS', Orientation.FORWARDS.as_json())
        self.assertEqual('"BACKWARDS"', JSONify.dumps(Orientation.BACKWARDS))


    def test_str(self):
        self.assertEqual('UNKNOWN{0x00}', str(Orientation.UNKNOWN))
        self.assertEqual('FORWARDS{0x02}', str(Orientation.FORWARDS))
        self.assertEqual('BACKWARDS{0x03}', str(Orientation.BACKWARDS))


    def test_int(self):
        self.assertEqual(3, int(Orientation.BACKWARDS))
        self.assertEqual(Orientation.FORWARDS, 2)


# --------------------------------------------------------------------------------------------------------------------

class TestDirection(MRCSTestCase):

    def test_keys(self):
        self.assertEqual(['FORWARD', 'REVERSE', 'UNKNOWN'], list(Direction.keys()))


    def test_items(self):
        self.assertEqual([Direction.FORWARD, Direction.REVERSE, Direction.UNKNOWN], Direction.items())


    def test_values(self):
        self.assertEqual([0, 1, 2], [member.value for member in Direction])


    def test_construct(self):
        self.assertEqual(Direction.REVERSE, Direction(1))

        with self.assertRaises(ValueError):
            Direction(99)


    def test_contains(self):
        self.assertTrue(2 in Direction)
        self.assertFalse(99 in Direction)
        self.assertFalse('FORWARD' in Direction)


    def test_for_orientation_heading(self):
        self.assertEqual(Direction.FORWARD, Direction.for_orientation_heading(Orientation.FORWARDS, Heading.UP))
        self.assertEqual(Direction.REVERSE, Direction.for_orientation_heading(Orientation.FORWARDS, Heading.DOWN))
        self.assertEqual(Direction.REVERSE, Direction.for_orientation_heading(Orientation.BACKWARDS, Heading.UP))
        self.assertEqual(Direction.FORWARD, Direction.for_orientation_heading(Orientation.BACKWARDS, Heading.DOWN))


    def test_for_orientation_heading_unassigned_heading(self):
        for orientation in Orientation:
            with self.assertRaises(ValueError):
                Direction.for_orientation_heading(orientation, Heading.UNASSIGNED)


    def test_for_orientation_heading_unknown_orientation(self):
        for heading in (Heading.UP, Heading.DOWN):
            with self.assertRaises(ValueError):
                Direction.for_orientation_heading(Orientation.UNKNOWN, heading)


    def test_for_mpu_config(self):
        self.assertEqual(Direction.FORWARD, Direction.for_mpu_config(False))
        self.assertEqual(Direction.REVERSE, Direction.for_mpu_config(True))


    def test_is_known(self):
        self.assertTrue(Direction.FORWARD.is_known())
        self.assertTrue(Direction.REVERSE.is_known())
        self.assertFalse(Direction.UNKNOWN.is_known())


    def test_as_json(self):
        self.assertEqual('REVERSE', Direction.REVERSE.as_json())
        self.assertEqual('"FORWARD"', JSONify.dumps(Direction.FORWARD))


    def test_str(self):
        self.assertEqual('FORWARD{0}', str(Direction.FORWARD))
        self.assertEqual('UNKNOWN{2}', str(Direction.UNKNOWN))


    def test_int(self):
        self.assertEqual(1, int(Direction.REVERSE))
        self.assertEqual(Direction.UNKNOWN, 2)


# --------------------------------------------------------------------------------------------------------------------

class TestHeading(MRCSTestCase):

    def test_keys(self):
        self.assertEqual(['UNASSIGNED', 'UP', 'DOWN'], list(Heading.keys()))


    def test_items(self):
        self.assertEqual([Heading.UNASSIGNED, Heading.UP, Heading.DOWN], Heading.items())


    def test_values(self):
        self.assertEqual([0, 1, 2], [member.value for member in Heading])


    def test_construct(self):
        self.assertEqual(Heading.DOWN, Heading(2))

        with self.assertRaises(ValueError):
            Heading(99)


    def test_contains(self):
        self.assertTrue(1 in Heading)
        self.assertFalse(99 in Heading)
        self.assertFalse('UP' in Heading)


    def test_construct_from_prolog(self):
        self.assertEqual(Heading.UP, Heading.construct_from_prolog('up'))
        self.assertEqual(Heading.DOWN, Heading.construct_from_prolog('down'))
        self.assertEqual(Heading.UNASSIGNED, Heading.construct_from_prolog('unassigned'))

        with self.assertRaises(KeyError):
            Heading.construct_from_prolog('sideways')


    def test_as_prolog(self):
        self.assertEqual('up', Heading.UP.as_prolog())
        self.assertEqual('down', Heading.DOWN.as_prolog())


    def test_prolog_round_trip(self):
        for heading in Heading:
            self.assertEqual(heading, Heading.construct_from_prolog(heading.as_prolog()))


    def test_for_orientation_direction(self):
        self.assertEqual(Heading.UP, Heading.for_orientation_direction(Orientation.FORWARDS, Direction.FORWARD))
        self.assertEqual(Heading.DOWN, Heading.for_orientation_direction(Orientation.FORWARDS, Direction.REVERSE))
        self.assertEqual(Heading.DOWN, Heading.for_orientation_direction(Orientation.BACKWARDS, Direction.FORWARD))
        self.assertEqual(Heading.UP, Heading.for_orientation_direction(Orientation.BACKWARDS, Direction.REVERSE))


    def test_for_orientation_direction_unknown_direction(self):
        for orientation in Orientation:
            with self.assertRaises(ValueError):
                Heading.for_orientation_direction(orientation, Direction.UNKNOWN)


    def test_for_orientation_direction_unknown_orientation(self):
        for direction in (Direction.FORWARD, Direction.REVERSE):
            with self.assertRaises(ValueError):
                Heading.for_orientation_direction(Orientation.UNKNOWN, direction)


    def test_is_assigned(self):
        self.assertFalse(Heading.UNASSIGNED.is_assigned())
        self.assertTrue(Heading.UP.is_assigned())
        self.assertTrue(Heading.DOWN.is_assigned())


    def test_as_json(self):
        self.assertEqual('UP', Heading.UP.as_json())
        self.assertEqual('"DOWN"', JSONify.dumps(Heading.DOWN))


    def test_str(self):
        self.assertEqual('UNASSIGNED{0}', str(Heading.UNASSIGNED))
        self.assertEqual('DOWN{2}', str(Heading.DOWN))


    def test_int(self):
        self.assertEqual(1, int(Heading.UP))
        self.assertEqual(Heading.DOWN, 2)


# --------------------------------------------------------------------------------------------------------------------

class TestNavigationConsistency(MRCSTestCase):
    """
    if you know any two terms, you can compute the third
    """

    def test_direction_heading_round_trip(self):
        for orientation in (Orientation.FORWARDS, Orientation.BACKWARDS):
            for heading in (Heading.UP, Heading.DOWN):
                direction = Direction.for_orientation_heading(orientation, heading)
                self.assertEqual(heading, Heading.for_orientation_direction(orientation, direction))


    def test_heading_direction_round_trip(self):
        for orientation in (Orientation.FORWARDS, Orientation.BACKWARDS):
            for direction in (Direction.FORWARD, Direction.REVERSE):
                heading = Heading.for_orientation_direction(orientation, direction)
                self.assertEqual(direction, Direction.for_orientation_heading(orientation, heading))


# --------------------------------------------------------------------------------------------------------------------

if __name__ == "__main__":
    unittest.main()
